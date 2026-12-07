---
title: "Three Terraform mirrors, one AWS provider file"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [aws, terraform, storage]
summary: "Three projects deployed private Fargate tasks in Seoul and Tokyo. Linking their AWS provider mirrors saved 657.11 MiB of runner disk. We also tested the same layout on Docker."
image: architecture.png
image_alt: "Seoul and Tokyo VPCs inside the AWS Cloud, with the Terraform runner and its provider volume outside AWS."
draft: false
---

PODBAG manages container images one file at a time. When several images contain identical files, its image store can keep a single copy. We wondered whether the same idea could help us run Terraform.

A project in Seoul and one in Tokyo can need the exact same AWS provider binary when their runners use the same platform and provider version. What if each project kept its own mirror path, but both paths pointed to one file? We expected to save disk space and let the operating system reuse the file pages already in RAM. We tested that idea with three projects, measuring disk allocation, resident file pages and Terraform process memory separately.

## Field test with a private Fargate service {#fargate}

We kept the three roots and deployed a working HTTP service in each. A public ALB accepted the test client’s /32 address. Two private Fargate tasks per service pulled the same image digest from regional ECR. The private subnets reached ECR and CloudWatch Logs through interface endpoints and fetched image layers through an S3 gateway endpoint.

![Field test with a private Fargate service](fargate.svg)

| Method | Mirror disk · MiB | File cache · MiB | Plan / lookup RSS · MiB | HTTP ready · s | Delete · s |
| --- | ---: | ---: | ---: | ---: | ---: |
| AWS CLI | — | — | {{n:87.59}} | {{n:54.79}} | {{n:240.04}} |
| Terraform CLI | {{n:1166.39}} | {{n:100.75}} | {{n:440.98}} | {{n:54.98}} | {{n:233.56}} |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:446.57}} | {{n:54.96}} | {{n:243.59}} |
| PODBAG | {{n:985.76}} | {{n:985.69}} | {{n:442.62}} | {{n:60.80}} | {{n:233.49}} |
| PODBAG + links | {{n:328.65}} | {{n:328.56}} | {{n:463.48}} | {{n:60.41}} | {{n:234.04}} |

The first two columns cover all three provider mirrors. For the other columns we report the median of one service cycle per root.

AWS CLI used direct ECS calls and had no provider mirror. Its separate CLI installation occupied {{n:199.64}} MiB, with {{n:24.42}} MiB resident after the cycles. Its RSS is from a service lookup. The Terraform plans reused the existing foundation state without refreshing it. Linux cache was sampled after each run. The macOS baseline was warm.

Three independent paths with hard links saved {{n:657.11}} MiB ({{n:66.66}}%) of disk and {{n:657.12}} MiB of resident provider pages against ordinary PODBAG.

A publishing script creates the links inside the volume. We ran the same publisher and three offline inits on a fresh Docker volume. It had one provider inode, used {{n:328.64}} MiB on disk and held {{n:328.56}} MiB in file cache. The disk counter covers allocated guest filesystem blocks and excludes engine images.

The median peak plan RSS went from {{n:442.62}} to {{n:463.48}} MiB. This run showed no reduction in Terraform process memory. RSS can include cached file pages. The storage saving applies to the machine running Terraform.

In all 15 deployments, both targets passed the ALB’s /healthz check with its exact HTTP 200 matcher. Each task checked the response body over loopback and emitted its counters to its own log stream. Each had two healthy targets and two tasks with the expected image digest. Both zones had a task in 15/15 observations.

Per task, the reservation was 512 MiB. Across 30 task samples we observed PID 1 RSS of {{n:0.39}}–{{n:0.43}} MiB, cgroup memory of {{n:1.68}}–{{n:2.37}} MiB and file cache of {{n:8.00}} KiB. The filesystem reported {{n:503.59}} MiB used. The compressed ECR image occupied {{n:1.81}} MiB per region.

Each foundation took {{n:152.64}}–{{n:164.04}} s to create and {{n:151.96}}–{{n:181.18}} s to destroy. Service timings include receipt of the current tasks’ validation logs and target deregistration. External client HTTP responses were verified during the pilot. The timed cycles used ALB health checks and task-local HTTP. The methods ran in a fixed order with three parallel roots. The network, ALB and task definition stayed in place between cycles.

After teardown the two-region audit found zero remaining benchmark resources in the checked categories. AWS accepted deletion of the task definitions. At audit time 6 retired revisions still showed DELETE_IN_PROGRESS.

[Live workload](https://github.com/SteelCrab/podbag/blob/46fc4dd0aa3e7fb6efc0bc930eb78ca03c0e9d4a/dev/bench/terraform-fargate/README.md) · [Raw measurements](https://github.com/SteelCrab/podbag/blob/46fc4dd0aa3e7fb6efc0bc930eb78ca03c0e9d4a/dev/bench/terraform-fargate/measurements.json) · [AWS private image pulls](https://docs.aws.amazon.com/AmazonECR/latest/userguide/vpc-endpoints.html) · [ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/delete-task-definition-v2.html)

## Initial test with a VPC and security group

Development Seoul, production Seoul and production Tokyo each run their own Terraform root. Each root creates a VPC and an application security group with empty ingress and egress rules. Outside AWS, one official Terraform image runs all three. A trusted publisher verifies the AWS package against the dependency lock, hashes its files and links each project mirror to the same stored bytes. Each consumer mounts the volume read-only.

![Seoul and Tokyo VPCs inside the AWS Cloud, with the Terraform runner and its provider volume outside AWS.](architecture.svg)

## Disk, file cache and process memory

On an Apple M5, Docker and PODBAG each ran in a Linux ARM64 VM with 5 vCPUs and 6 GiB. We used Terraform 1.10.0 and AWS provider 5.0.0. After evicting only the Linux test files, we initialized the three roots in sequence and measured resident pages by inode. With ordinary copies, the cache grew from 328.56 to 657.12 to 985.69 MiB. With linked files it stayed at 328.56 MiB.

| Linux mirrors | Disk · MiB | File cache · MiB | Peak plan RSS · MiB |
| --- | ---: | ---: | ---: |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:401.11}} |
| PODBAG | {{n:985.77}} | {{n:985.69}} | {{n:434.85}} |
| PODBAG · hard links | {{n:328.64}} | {{n:328.56}} | {{n:432.81}} |

RSS is the median of the three sampled process-tree peaks. Page cache and RSS can overlap. The plan still needed about 433 MiB with linked mirrors. A shared Terraform mirror also stores one copy when separate paths are unnecessary. A Docker volume on the same kind of filesystem can use hard links too.

For comparison, native macOS Terraform used 1,166.39 MiB for its three mirrors and 399.97 MiB peak plan RSS. Its provider pages were already resident after copying. The AWS CLI needed no Terraform provider. Its installation occupied 199.64 MiB, of which 31.94 MiB was resident after the VPC lookups. The median peak RSS of those read-only commands was 127.48 MiB.

## Create and destroy in AWS

Each method created and deleted one VPC and one application security group per root. The totals below sum three runs, one per root. Terraform times include init, plan, apply and destroy. AWS CLI times cover direct create and delete commands. Separate verification queries and downloads are excluded.

| Method | Create · s | Delete · s | Total · s |
| --- | ---: | ---: | ---: |
| AWS CLI | {{n:10.23}} | {{n:5.73}} | {{n:15.96}} |
| Terraform CLI | {{n:13.46}} | {{n:13.94}} | {{n:39.24}} |
| Docker | {{n:13.20}} | {{n:13.34}} | {{n:32.20}} |
| PODBAG | {{n:12.75}} | {{n:12.62}} | {{n:29.76}} |
| PODBAG · hard links | {{n:14.05}} | {{n:13.65}} | {{n:32.41}} |

All 15 VPCs and 15 application security groups were removed. Queries in Seoul and Tokyo also found zero remaining route tables, network ACLs, security groups or network interfaces for those VPC IDs.

## Run the example

Start with the offline test. For a team deployment the example uses separate S3 state keys, native locking, KMS encryption, an account guard and short-lived role credentials. The live timings used local state. They do not measure this S3 backend.

```sh
cd dev/bench/terraform-aws
export TF_MIRROR_VOLUME=tf-aws-example
./prepare.sh "$TF_MIRROR_VOLUME"
podbag run --rm --network none -v "$PWD:/lab:ro" -v "$TF_MIRROR_VOLUME:/store:ro" \
  --entrypoint /bin/sh docker.io/hashicorp/terraform:1.10.0 /lab/tests/offline.sh
```

[Example and setup](https://github.com/SteelCrab/podbag/tree/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws) · [Raw observations](https://github.com/SteelCrab/podbag/blob/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws/measurements.json) · [AWS security guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/terraform-aws-provider-best-practices/security.html) · [AWS architecture icons](https://aws.amazon.com/architecture/icons/)

---
title: "Three Terraform mirrors, one AWS provider file"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [aws, terraform, storage]
summary: "The third project brought the ordinary mirrors to 985.77 MiB on disk. Three separate mirror paths backed by hard links occupied 328.64 MiB."
image: architecture.png
image_alt: "Seoul and Tokyo VPCs inside the AWS Cloud, with the Terraform runner and its provider volume outside AWS."
draft: false
---

PODBAG manages container images one file at a time. When several images contain identical files, its image store can keep a single copy. We wondered whether the same idea could help us run Terraform.

A project in Seoul and one in Tokyo can need the exact same AWS provider binary when their runners use the same platform and provider version. What if each project kept its own mirror path, but both paths pointed to one file? We expected to save disk space and let the operating system reuse the file pages already in RAM. We tested that idea with three projects, measuring disk allocation, resident file pages and Terraform process memory separately.

## Where the files live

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

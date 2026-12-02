---
title: "Kind without containerd: 30 pods in 444 MiB with Podbag"
date: 2026-12-02
author: steelcrab
categories: [engineering, benchmarks]
tags: [kind, kubernetes, k3s, cri, containerd]
summary: "We let Podbag run the pods of a Kind cluster in place of the node's containerd. A node with 30 pods held 444 MiB in place of 749 MiB. Then we ran Kubernetes conformance, 1,000 pods and 8 hours of faults."
image: card-en.png
image_alt: "Kind without containerd: 30 pods in 444 MiB with Podbag"
draft: false
---

A Kind node is a container. Inside it, containerd runs the pods. Podbag has its own CRI server, `podbag cri serve`. CRI is the interface the kubelet uses to start pods. So we asked one question: what happens when Podbag runs the pods of a Kind node?

We measured the memory first. Then we tested if the result can be trusted. The choice is now an experimental setting on podbag's main branch, and it comes with the next release.

## What changes in the node

- **With containerd**: the kubelet calls containerd. Each pod gets a shim process and a pause process, and then its application.
- **With Podbag**: the kubelet calls `podbag cri serve`. Each pod gets its application only. One small process watches all the containers of the node.

So each pod adds 3 processes to a node with containerd, and 1 process with Podbag.

## Memory in a Kind cluster

Linux VM on a laptop · Ubuntu 26.04 · ARM64 · 4 CPUs · 3.8 GiB · kind v0.33.0 · `kindest/node` v1.35.8 · podbag 0.4.1 · pods: `busybox:1.36` running `sleep`

Podbag ran the Kind nodes in both columns. Only the runtime inside the nodes changed. We created a cluster and added pods in steps of 10. Each value is the memory that the system holds for the cluster, as the median of 3 rounds.

| Cluster | containerd in the nodes | Podbag in the nodes |
|---|---:|---:|
| 1 node, no pods | {{n:492.8}} MiB | {{n:386.8}} MiB |
| 1 node, 30 pods | {{n:748.7}} MiB | {{n:444.2}} MiB |
| 3 nodes, no pods | {{n:711.4}} MiB | {{n:526.9}} MiB |
| 3 nodes, 30 pods | {{n:970.8}} MiB | {{n:584.6}} MiB |
| Each added pod | {{n:8.5}} MiB | {{n:1.9}} MiB |
| Each added worker node | {{n:109}} MiB | {{n:70}} MiB |

With 30 pods on one node, the cluster held {{n:304.5}} MiB less. Most of it comes from the pods: a pod cost {{n:1.9}} MiB in place of {{n:8.5}} MiB.

## Can it be trusted?

A small number is not enough. A runtime must be correct, and it must stay correct for hours. So we built two k3s clusters of four nodes each on AWS. One ran its pods with the containerd of k3s. The other ran them with `podbag cri serve`. The machines and the k3s version were the same.

8 × m7i-flex.large · x86_64 · 2 vCPU · 8 GiB · Ubuntu 26.04.1 LTS · Linux 7.0.0-1018-aws · k3s v1.37.2+k3s1 · containerd 2.3.7-k3s1 · Podbag: builds of the main branch of 2026-12-01, all in [18aeb37](https://github.com/SteelCrab/podbag/commit/18aeb37cfd7baf673e0ffea88fff52e0ffa0dcbf)

### Conformance and real applications

- **Kubernetes conformance**: Podbag passed 461 of 462 tests. The one test that failed checks the API server, and it failed on the containerd cluster too.
- **CRI validation** (critest v1.37.0): 117 tests passed and none failed.
- **Real applications**: 13 of 13 checks passed. They cover a web rollout, Redis, PostgreSQL with a volume whose data survives a pod restart, ConfigMap, Secret, Service DNS, a Job of 20 pods, logs, a CronJob and port-forward. A rolling update under load failed 0 of 532 requests.

### 300 pods, then {{n:1000}} pods

We started 300 pods on the four nodes and removed them. Then a Job ran {{n:1000}} short pods, 25 at a time. "Runtime" below means the processes of the container runtime on one node. PSS is the memory a process holds, with shared pages counted once.

| Measurement | containerd | Podbag |
|---|---:|---:|
| 300 pods ready | {{n:21}} s | {{n:15}} s |
| 300 pods removed | {{n:15}} s | {{n:14}} s |
| {{n:1000}} short pods done | {{n:138}} s | {{n:105}} s |
| Runtime processes per node, 0 → 75 pods | 3–9 → 153–159 | 2 → 2 |
| Runtime memory per node (PSS), 0 → 75 pods | 135–149 → 575–596 MiB | {{n:6.8}}–{{n:9.7}} → {{n:6.8}}–{{n:9.7}} MiB |
| Runtime open files per node, 0 → 75 pods | 61–181 → {{n:3012}}–{{n:3126}} | 22–37 → 402–407 |

All {{n:1000}} pods succeeded on both clusters. After the test, Podbag left nothing behind: the cgroups, mounts, network namespaces and open files were as before.

### Eight hours with faults

Each cluster served HTTP requests through a Service and wrote rows to PostgreSQL for 8 hours. Every 5 minutes a script made a fault on one node, 93 in all: a web server process killed (23), the runtime killed (16), the kubelet restarted (16), the processes that watch the containers killed (16), the node cut off from the server for 30 seconds (15) and the node rebooted (7).

| Measurement | containerd | Podbag |
|---|---:|---:|
| Requests sent | {{n:133440}} | {{n:132857}} |
| Requests that failed | {{n:0.27}}% | {{n:0.26}}% |
| Database writes that failed | 27 of {{n:2831}} | 19 of {{n:2832}} |
| Runtime memory per node (PSS) | 132–193 MiB | {{n:7}}–{{n:9.5}} MiB |
| Runtime open files per node | 60–181 | 27–32 |

At the end all four nodes were ready and every pod was running. Every database write that got an answer was in the table. Podbag's memory and open files did not grow in 8 hours.

## Use it

The choice is experimental, and containerd stays the default.

```sh
podbag kube create --runtime podbag
kubectl get nodes -o wide      # CONTAINER-RUNTIME shows podbag://
```

- In Podbag Desktop and in the TUI, choose **Podbag (experimental)** under **Pod runtime** when you create the local cluster.
- It needs the Podbag VM on macOS, or a rootful Podbag engine on Linux.
- The nodes use the stock Kind node image. Podbag mounts four small files into each node, so no node image is built.
- A reset keeps the choice.

[The change on GitHub](https://github.com/SteelCrab/podbag/pull/252) · [Kind](https://kind.sigs.k8s.io/) · [k3s](https://k3s.io/) · [critest](https://github.com/kubernetes-sigs/cri-tools) · [Kubernetes conformance](https://github.com/cncf/k8s-conformance)

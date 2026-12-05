---
title: "Podbag Desktop · Kubernetes and settings"
date: 2026-11-27
author: team
categories: [how-to]
tags: [desktop, gui, kubernetes, settings]
summary: "Choose a cluster, create a local one, see its pods, services, deployments, volume claims and OpenShift Routes, and set the startup, the language, the theme, the VM, updates and the terminal command."
image: gui-settings-en.png
image_alt: "The Settings page of Podbag Desktop"
outline: "In this guide"
draft: false
---

Podbag Desktop shows Kubernetes clusters next to your containers. **Settings** has the options of the app, the engine and the VM.

**Time** 5 minutes.

## Look at a Kubernetes cluster

The app uses `kubectl` and its contexts. Install `kubectl` first.

1. Click **Kubernetes** in the sidebar. The **Clusters** list shows the local cluster and the contexts of your kubeconfig. **State** shows **Connected** or **Not reachable**. **Current context** is the one that `kubectl` uses now.
2. Click a cluster. The page shows **Pods**, **Services**, **Deployments** and **Volume claims**, each in a tab. The sidebar lists them under **Kubernetes**, each with its count.
3. Choose another cluster in **Cluster context**. To go back to the list, click **Kubernetes** in the sidebar.
4. Check **All namespaces** to see all namespaces. Otherwise you see the context's namespace.

![The Clusters list of Podbag Desktop with the dev, staging and ocp contexts](gui-clusters-en.png)

![The Pods list of the dev context in Podbag Desktop](gui-kubernetes-en.png)

Click an item to see all of it as JSON. The Kubernetes page only reads. It changes nothing in the cluster. A cluster that does not answer shows the message of `kubectl` and a **Clusters** button back to the list.

## Create a local cluster

The Desktop packages include Kind. Install `kubectl` and the Docker CLI too.

1. In the **Clusters** list, click **Add cluster**. **Install local Kubernetes** opens. When you already have a local cluster, the button is **Manage local cluster**.
2. Choose the engine. On macOS, **Podbag virtual machine** is the default.
3. Choose the **Kubernetes version** and the **Node count**.
4. Under **Pod runtime**, keep **containerd** or choose **Podbag (experimental)**.
5. Click **Create cluster**. You can close the window. The creation continues.

**Reset cluster** makes the cluster again with the same settings. **Remove** deletes it. Both delete its workloads and data. **Settings** › **Local cluster** opens the same window.

## Look at OpenShift Routes

On an OpenShift cluster, the Kubernetes page also has a **Routes** tab, and the sidebar lists **Routes**. A Route is the public address of a Service. The app shows Routes only when the cluster's API serves `route.openshift.io/v1`. Other clusters have no Routes tab.

![The Routes list of the ocp context in Podbag Desktop](gui-routes-en.png)

The list shows the **Host**, **Path**, **Service** and **TLS** mode of each Route. Click a host to open its address in the browser. The address starts with `https://` when the Route has TLS settings. Otherwise it starts with `http://`.

**Migrate** does not copy Routes. A Route's host belongs to its cluster.

## Change the settings

Open **Settings** in the sidebar, or press `⌘,` (`Ctrl+,` on Linux and Windows).

![The Settings page of Podbag Desktop](gui-settings-en.png)

- **Search settings:** type the name of a setting or a related word.
- **Startup:** **Open Podbag Desktop when I sign in**.
- **Language:** **Same as the system** or one of eight languages.
- **Theme:** **Same as the system**, **Light** or **Dark**.
- **Engine:** see [Engines, the docker command and migration](../gui-engines/).
- **Network**, **Registry proxies** and **Builders:** the engine's network defaults, the proxies to image registries and the Buildx builders.
- **Local cluster:** see above.
- **Virtual machine:** on macOS and Windows. See below. On macOS, **VM storage** and **Synchronized shares** are also here.
- **Notifications:** choose if routine tasks show popups. Errors always show. The bell in the title bar lists the latest messages.
- **Updates:** see below.
- **Terminal command:** what terminals run for `podbag`. When they find none, **Install** adds the command. It uses the app's podbag, so it is updated with the app.
- **About:** what podbag is.

## Set the virtual machine

**Virtual machine** shows the VM's state, the resources in use, how long it has run and its disk. **Start VM**, **Stop VM** and **Restart VM** are also here. After the VM powered off because it was idle, the state is **Sleep mode**. The next container command starts the VM again.

![The Virtual machine section of the Podbag Desktop settings](gui-vm-en.png)

1. Change **CPUs**, **Memory (GB)** or **Power off when idle (minutes)**. `0` means never.
2. Click **Apply**.
3. When the VM runs, the app asks when to use the new settings: **Restart now** or **At the next start**. It also says how many containers will stop.

**Shared folders** lists the Mac folders that containers can mount. Only these folders can be bind mounts.

## Update podbag

**Updates** shows the versions of the app, the engine and the terminal's podbag, the latest version and the last check.

![The Updates section of the Podbag Desktop settings](gui-updates-en.png)

- **Check for updates** looks for a new version. The app also looks once a day.
- **Update podbag** updates the terminal's podbag and the app. Then the app starts again.

When a new version is out, the status bar also shows it. Click it, or **Updates** in the title bar, to open **Updates**.

## More

[GUI practice](/training/) has hands-on modules that you start in **Training**. The [podbag usage guide](https://github.com/SteelCrab/podbag/blob/main/docs/usage.md) has more about the app. Back to [how to use the GUI](/training/gui/).

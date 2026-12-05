---
title: "Podbag TUI · Pull and clean up images"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, images, registry]
summary: "Find an image on Docker Hub, pull it from a registry, run it, look inside it and remove the images you do not need."
image: tui-pull-en.png
image_alt: "The Pull image window of podbag tui with Docker Hub results for nginx"
outline: "In this guide"
draft: false
---

Press `2` to open the Images list. It shows each image's name with its tags, its size and its age. The details show its ID, its tags, the containers that use it and its size.

**Time** 5 minutes.

![The Images list of podbag tui with the nginx:alpine image selected, its buttons, its tags and its size](tui-images-en.png)

The buttons above the list are the image actions: **Pull image**, **Run container**, **Image details**, **Scan image** and **Import from Docker**. Press the key or click the button.

podbag can compress the images that no container uses. The size then shows how much smaller the image is, for example `3MB (−63%)`.

## Pull an image

1. Press `p`. The **Pull image** window opens. On any list, `Ctrl+Shift+P` also opens it.
2. Type a name, for example `nginx`. On Docker Hub, the results show after two letters.
3. Choose a result with `↑` `↓` and press `Enter`. The TUI asks for the tag. Leave it empty for `latest`.

![The Pull image window of podbag tui with Docker Hub results for nginx](tui-pull-en.png)

You can also type the full name with its tag, for example `nginx:alpine`, and press `Enter`. The message line shows the progress, then `Pulled nginx:alpine`.

## Pull from another registry

- `Tab` and `Shift+Tab` change where you pull from: Docker Hub, GitHub, Amazon ECR, Quay.io, Google Artifact Registry, GitLab, Azure Container Registry or another registry.
- `F2` opens the list of registries. Type to filter it.
- Some registries need a host, for example your Amazon ECR address. The window then shows a host line.
- `F3` logs in to the registry. The actions menu (`a`) also has **Log in**: choose a registry and log in before you pull.

The search works on Docker Hub only. For the other registries, type the image name.

## Run, look inside and scan

- `R` opens **Run container** with the selected image. [Manage containers](../tui-containers/) shows the form.
- `I` opens **Image details**. It shows the image's tags and digests. With podbag, it also shows the files and the layers: a file shows the layer that wrote it, and a layer shows the files that it added or changed.
- `S` scans the image with Trivy. Install Trivy first. The TUI shows the packages and the findings by severity.

## Remove images

- `d` removes the selected image. The TUI asks first.
- `c` cleans up: it removes the images that no container uses. The TUI asks first.

## Copy images from Docker

When the engine is podbag, press `M`. The actions menu (`a`) also has **Import from Docker**. It lists Docker's images. Choose them with `Space` and press `Enter`. Check the list, then the TUI copies them into podbag.

## Next

[Manage volumes and networks](../tui-volumes-networks/).

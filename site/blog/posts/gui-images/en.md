---
title: "Podbag Desktop · Pull and manage images"
date: 2026-11-27
author: team
categories: [how-to]
tags: [desktop, gui, images, registry]
summary: "Search Docker Hub, pull from other registries, log in, import images from Docker, look inside an image and remove the images you do not need."
image: gui-pull-en.png
image_alt: "The Pull image panel of Podbag Desktop with the results for nginx"
outline: "In this guide"
draft: false
---

Open **Images** in the sidebar. The list shows each image once, by its ID. **Name** shows its repository names and **Tags** shows their tags. The list also shows the ID, the size and the creation time. A compressed image shows its size on disk and how much smaller it got. See [Compress idle images](../idle-image-compression/).

**Search** finds names, tags, IDs and digests.

![The Images list of Podbag Desktop](gui-images-en.png)

**Time** 5 minutes.

## Pull an image from Docker Hub

1. Click **Pull image**. On any page, you can also press `⌘⇧P` (`Ctrl+Shift+P` on Linux and Windows).
2. Type a name, for example `nginx`. The panel searches Docker Hub while you type.
3. Choose a result with `↑` `↓` and press `Enter`, or click it. Then choose a tag.

The first row pulls exactly what you typed. You can also paste a full reference, such as `ghcr.io/owner/app:1.0`. The panel shows the progress. When the pull is done, the image is in the list. `Esc` goes back one step, then closes the panel.

![The Pull image panel of Podbag Desktop with the results for nginx](gui-pull-en.png)

## Pull from another registry

Click the registry button at the right of the search box. It shows **Docker Hub** at first. The **Pull from** menu lists GitHub, Amazon ECR, Quay.io, Google Artifact Registry, GitLab, Azure Container Registry and many more. Type in **Search** to find one. For any other registry, choose **My registry…** and type its address.

Some registries need an address, for example `contoso.azurecr.io`. The panel asks for it once and remembers it.

![The Pull from menu lists the registries](gui-registries-en.png)

## Log in to a registry

Click **Log in** next to a registry in the **Pull from** menu. Enter your user name and your password or token, and click **Log in**. Some cloud registries log in with their own command line. Then the panel shows the command to run in a terminal, for example `az acr login --name <registry-name>`.

## Import images from Docker

When the engine is podbag and Docker is installed, **Images** has **Import from Docker**. It lists Docker's images. The images that podbag already has show **Already here**. Check the images you want and click **Copy to podbag**. Nothing in Docker changes.

![The Import images from Docker window of Podbag Desktop](gui-import-en.png)

## Run an image

**Run** on an image row opens the run form with that image filled in. See [Run a container](../gui-containers/).

## See and remove images

Click an image to open its details. They have five tabs.

- **Info:** the tags, the size and the containers that use the image.
- **Inspect:** all that the engine knows about the image, as JSON.
- **Security:** **Scan image** lists the packages and the known vulnerabilities. It needs [Trivy](https://trivy.dev/).
- **Files:** each file and its size. Click a file to see the images that share it, the layer it came from and the build command of that layer.
- **Layers:** choose a layer to see the files that it added or modified.

**Files** and **Layers** show when the engine can do them. podbag can.

![The Files tab of the nginx:alpine image in Podbag Desktop](gui-image-files-en.png)

**Remove** removes the image. **Clean up** removes all images that no container uses. The app asks first.

## Next

[Volumes and networks](../gui-volumes-networks/).

---
title: "Podbag Training · Save a container's changes as an image"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, images, training]
summary: "See the files a container changed, save them as a new image, and write the container's files to a tar archive."
outline: "Training flow"
draft: false
---

A container writes its changes on top of its image. The image itself stays the same. In this module, you list those changes, save them as a new image with `commit`, and write all the container's files to a tar archive with `export`.

**Time** 10 minutes.

![The container app writes /hello.txt; podbag commit turns its changes into the image app-snapshot:1, and podbag export writes its files to app.tar](architecture-en-light.svg)

## Start the module

You need Podbag Desktop and the CLI, version 0.4.0 or later.

Open **Training** in Podbag Desktop and select **Save a container's changes as an image**. New modules appear after **Refresh**. Or run this command in a terminal:

```sh
podbag lab start container-changes
```

Continue at the `training $` prompt.

To do the steps in the TUI instead of Podbag Desktop, add `--tui`.

```sh
podbag lab start container-changes --tui
```

In the TUI, press `:` to open the training shell for a command step, type `exit` to return to the TUI, and press `q` to end the session.

## Pull the image

A practice session starts with an empty image store. The containers in this module run from `docker.io/library/busybox:1.37.0`, so pull it first.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **In Podbag Desktop:** Select **Practice containers → Pull docker.io/library/busybox:1.37.0**.
- **In the TUI:** Open **Images**, press `p`, type `docker.io/library/busybox:1.37.0` and press `Enter`.

Podbag checks that the image is stored.

## Run a container that writes a file

Run a container named `app`. It writes one file, `/hello.txt`, and ends. There is no `--rm`, so the stopped container stays.

```sh
podbag run --name app docker.io/library/busybox:1.37.0 sh -c 'echo "Hello from app" > /hello.txt'
```

Podbag checks that `app` exited with code 0.

## List the files the container changed

`diff` lists the paths a container changed. `A` means added, `C` changed and `D` deleted.

```sh
podbag diff app
```

The list has `A /hello.txt`. It also has files that podbag adds to every container, such as `/etc/hosts`. Podbag checks the output for `A /hello.txt`.

## Save the changes as an image

`commit` makes a new image: the container's image plus its changes.

```sh
podbag commit app app-snapshot:1
```

podbag prints the new image ID. Podbag checks that the image `app-snapshot:1` exists.

## Read the file from the new image

Start a new container from the new image. It reads the file that `app` wrote.

```sh
podbag run --rm app-snapshot:1 cat /hello.txt
```

The terminal prints `Hello from app`. Podbag checks this output.

## Export the container's files

`export` writes all the files of a container as one tar archive. Volumes are not in it. `-o` names the file.

```sh
podbag export -o app.tar app
```

The archive lands in the practice directory. Podbag checks that `app.tar` is there. A tar from `export` is a plain folder tree, not an image. Use `save` (in the module "Copy files and move an image as an archive") to keep an image.

## Clean up and finish

Remove the container and the new image in the same terminal. Then end the session.

- **In Podbag Desktop:** Select **Practice containers → app → Remove** and confirm.
- **In the TUI:** Select `app` in **Containers**, press `d`, then `y`.
- **In Podbag Desktop:** Select **Practice containers → Remove image app-snapshot:1** and confirm.
- **In the TUI:** Select `app-snapshot:1` in **Images**, press `d`, then `y`.

```sh
podbag rm app
podbag rmi app-snapshot:1
exit
```

The temporary practice session is removed, `app.tar` with it. Training shows the module as complete.

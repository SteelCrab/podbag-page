---
title: "Podbag Training · Keep files across containers"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "A volume stores files that can survive container removal."
image: read-en.png
image_alt: "Keep files across containers"
outline: "Training flow"
draft: false
---

A volume stores files that can survive container removal. Watch the animation and then try the same sequence with `app-a` and `app-b`.

**Time** 15 minutes

![app-a writes note.txt into the volume training-data and app-b reads it; the volume stays after both containers are removed](architecture-en-light.svg)

## Beginner course

[Run your first container](../container-basics/) → [Open a web server in the browser](../web-basics/) → **Keep files across containers** → [Replace and clean up a web service](../web-service-lifecycle/)

[![A volume survives container replacement](volume-life.webp)](volume-life.mp4)

## Start the practice session

You need Podbag Desktop and the CLI, version 0.4.0 or later.

Open **Training** in Podbag Desktop and select **Keep files across containers**. New modules appear after **Refresh**. Run the start command it shows in your terminal.

```sh
podbag lab start volume-persistence
```

Continue when it shows the `training $` prompt. The practice session has its own image store, and it starts empty.

![Start the practice session](start-en.png)

To do the steps in the TUI instead of Podbag Desktop, add `--tui`.

```sh
podbag lab start volume-persistence --tui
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

![The Pull docker.io/library/busybox:1.37.0 button on Practice containers](gui-pull-en.png)

## Create the volume

Create the named volume `training-data` in the practice session.

```sh
podbag volume create training-data
```

- **In Podbag Desktop:** Select **Practice volumes → Create volume training-data**.
- **In the TUI:** Open **Volumes**, press `v`, type `training-data` and press `Enter`.

![Create the volume](create-en.png)

## Write a file from app-a

`-v training-data:/data` connects the volume to the container. The command writes `note.txt` and `app-a` exits.

```sh
podbag run --name app-a --network none -v training-data:/data docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "hello from app-a" > /data/note.txt'
```

![Write a file from app-a](write-en.png)

## Remove app-a

Remove the stopped container. The volume stays in the practice session.

```sh
podbag rm app-a
```

- **In Podbag Desktop:** Select **Practice containers → app-a → Remove** and confirm.
- **In the TUI:** Select `app-a` in **Containers**, press `d`, then `y`.

![Remove app-a](removeWriter-en.png)

## Read the file from app-b

`app-b` mounts the same volume. The `:ro` suffix makes it read-only. The terminal displays `hello from app-a`.

```sh
podbag run --name app-b --network none -v training-data:/data:ro docker.io/library/busybox:1.37.0 cat /data/note.txt
```

![Read the file from app-b](read-en.png)

![Read the file from app-b](terminal-read-en.png)

## Remove app-b

Remove the second container to release the volume before you delete it.

```sh
podbag rm app-b
```

- **In Podbag Desktop:** Select **Practice containers → app-b → Remove** and confirm.
- **In the TUI:** Select `app-b` in **Containers**, press `d`, then `y`.

![Remove app-b](removeReader-en.png)

## Open the volume details

`volume inspect` shows the volume's details, such as its name and mount point. Run the command, or open the volume in Desktop or the TUI.

```sh
podbag volume inspect training-data
```

- **In Podbag Desktop:** Select **Practice volumes → training-data**.
- **In the TUI:** Select `training-data` in **Volumes** and press `Enter`.

Podbag checks that the details name `training-data`.

![Open the volume details](inspect-en.png)

![Open the volume details](gui-inspect-en.png)

## Delete the volume

`volume rm` deletes the volume and the files in it. Run the command, or delete it in Desktop or the TUI. In Desktop, confirm that the dialog names `training-data`.

```sh
podbag volume rm training-data
```

- **In Podbag Desktop:** Select **Practice volumes → training-data → Remove** and confirm.
- **In the TUI:** Select `training-data` in **Volumes**, press `d`, then `y`.

Podbag checks that `training-data` is gone.

![Delete the volume](delete-en.png)

![Delete the volume](gui-delete-en.png)

## Check the volume list

Return to the same terminal. The volume list no longer contains `training-data`.

```sh
podbag volume ls
```

![Check the volume list](checkVolumes-en.png)

## Finish the practice session

Run the command shown in the final step. Training records completion after the practice environment has been removed.

```sh
exit
```

![Finish the practice session](finish-en.png)

![Training shows all steps complete](complete-en.png)

[Next module · Replace and clean up a web service](../web-service-lifecycle/)

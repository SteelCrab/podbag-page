---
title: "Podbag Training · Pause and rename a container"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Freeze a running web server with podbag pause, let it run again, and give it a new name without stopping it."
outline: "Training flow"
draft: false
---

`podbag pause` freezes every process of a container. The processes keep their memory, but they do not run. `podbag unpause` lets them run again from the same point. `podbag rename` gives a container a new name while it runs. In this module, you do both with a small web server.

**Time** 10 minutes.

![The terminal runs the web server web with the port 127.0.0.1:18090, pauses and unpauses it and renames it to site; the browser opens the page](architecture-en-light.svg)

## Start the module

Open **Training** in Podbag Desktop and select **Pause and rename a container**. New modules appear after **Refresh**. Or run this command in a terminal:

```sh
podbag lab start pause-and-rename
```

You need Podbag 0.4.0 or later. Continue at the `training $` prompt.

To do the steps in the TUI instead of Podbag Desktop, add `--tui`.

```sh
podbag lab start pause-and-rename --tui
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

## Run a web server

Run a small web server named `web`. It serves the text `Hello from web` and publishes port `18090` on your computer. Use the port shown in Training if `18090` is already in use.

```sh
podbag run -d --name web -p 127.0.0.1:18090:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && echo "Hello from web" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

Podbag checks that `web` publishes the port and that the page shows `Hello from web`.

## Pause the container

```sh
podbag pause web
```

- **In Podbag Desktop:** Select **Practice containers → web → Pause**.
- **In the TUI:** Select `web` in **Containers** and press `p`.

The server is frozen. If you open `http://127.0.0.1:18090/` now, the page does not load. Podbag checks that `web` is in the state `paused`.

## See Paused in the list

```sh
podbag ps
```

The status of `web` ends with `(Paused)`. A paused container still counts as up, so plain `podbag ps` lists it. Podbag checks that the output contains `(Paused)`.

## Unpause the container

```sh
podbag unpause web
```

- **In Podbag Desktop:** Select **Practice containers → web → Resume**.
- **In the TUI:** Select `web` in **Containers** and press `p`.

The server runs again and answers requests. Podbag checks the page again.

## Rename the container

`podbag rename` changes only the name. The container, its process and its port stay the same.

```sh
podbag rename web site
```

Podbag checks that `site` publishes the same port and shows the same page.

## Check that the old name is gone

```sh
podbag ps -a
```

The list has `site` and no `web`. Podbag checks that no container is named `web`. Use the new name in every command from now on.

## Open the page in the browser

In Podbag Desktop, go to **Practice containers → site → View ports**. Select **Open in browser**. The page displays **Hello from web**. Podbag checks for an HTTP 200 response and this text.

- **In Podbag Desktop:** Select **Practice containers → site → View ports → Open in browser**.
- **In the TUI:** Open `http://127.0.0.1:18090/` in a browser. When the page shows, press `o`.

## Clean up and finish

`site` is still running. `rm -f` stops it and removes it.

- **In Podbag Desktop:** Select **Practice containers → site → Remove** and confirm.
- **In the TUI:** Select `site` in **Containers**, press `d`, then `y`.

```sh
podbag rm -f site
exit
```

The temporary practice resources are removed. Training shows the module as complete.

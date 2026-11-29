---
title: "Podbag Training · Connect two containers by name"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, desktop, networks, training]
summary: "Put two containers on one network, reach a server by its name, and publish only the container that needs a port."
image: call-step-en.png
image_alt: "Training shows the command that calls the api server by name"
outline: "Training flow"
draft: false
---

Containers on the same network can reach each other by name. In this module, you run a server with no published port. Another container calls it by name, and a web server shows its page in your browser.

**Time** 10–15 minutes. This module follows [Recover a web server with logs](../web-service-recovery/).

![On the network lab-net, a one-time container and the web server reach api by name; only web publishes a port, 127.0.0.1:18083](architecture-en-light.svg)

## Start the module

You need Podbag Desktop and the CLI, version 0.4.0 or later.

Open **Training** in Podbag Desktop and select **Connect two containers by name**. New modules appear after **Refresh**. Run the start command it shows in your terminal.

```sh
podbag lab start container-network
```

Continue when it shows the `training $` prompt. The practice session has its own image store, and it starts empty.

![Training lists the network steps and shows the start command](start-en.png)

To do the steps in the TUI instead of Podbag Desktop, add `--tui`.

```sh
podbag lab start container-network --tui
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

## Create a network and run the api server

Copy each command from Training. First, create a network named `lab-net`.

```sh
podbag network create lab-net
```

Then run a small server named `api` on that network. It serves the text `Hello from api` on port `8080`. Unlike `web` later, this command does not publish a port with `-p 127.0.0.1:…`. Your computer cannot open this server directly.

```sh
podbag run -d --name api --network lab-net docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Hello from api" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

## Call the server by name

Run a one-time container on the same network. It asks for `http://api:8080/`. Podbag adds the name of each container on `lab-net` to the others, so `api` leads to the server. The `--rm` option removes this container when the command ends.

```sh
podbag run --rm --network lab-net docker.io/library/busybox:1.37.0 wget -qO- http://api:8080/
```

![Training highlights the command that calls api by name](call-step-en.png)

The terminal prints the page of `api`. Podbag checks this output.

![The terminal prints Hello from api](terminal-call-en.png)

## Publish a web server that uses api

Run a second server named `web` on `lab-net`. When it starts, it gets the page from `api` and serves a copy. Only `web` publishes a port. Use the port shown in Training if the default `18083` is already in use.

```sh
podbag run -d --name web --network lab-net -p 127.0.0.1:18083:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && wget -qO /www/index.html http://api:8080/ && exec httpd -f -p 8080 -h /www'
```

Go to **Practice containers → web → View ports**. Select **Open in browser**. The page displays **Hello from api**. Podbag checks for an HTTP 200 response and this text.

- **In Podbag Desktop:** Select **Practice containers → web → View ports**.
- **In the TUI:** Select `web` in **Containers** and press `Enter`.
- **In Podbag Desktop:** Select **Open in browser**.
- **In the TUI:** Open `http://127.0.0.1:18083/` in a browser. When the page shows, press `o`.

In a terminal, `podbag ps` shows the same mapping in its PORTS column: `127.0.0.1:18083->8080/tcp`. The step itself is done in Desktop or the TUI.

![The web server details show the localhost address and browser button](ports-en.png)

![The web page displays Hello from api](page-en.png)

## Clean up and finish

Stop `web` with `podbag stop web`, or in Desktop or the TUI. Then remove both containers and the network in the same terminal. `api` is still running, so `-f` stops it before removing it. A network can be removed when no container uses it.

- **In Podbag Desktop:** Select **Practice containers → web → Stop**. The Stop button is the □ icon at the right end of the `web` row.
- **In the TUI:** Select `web` in **Containers** and press `x`.
- **In Podbag Desktop:** Select **Practice containers → web → Remove** and confirm.
- **In the TUI:** Select `web` in **Containers**, press `d`, then `y`.
- **In Podbag Desktop:** Select **Practice containers → api → Remove** and confirm.
- **In the TUI:** Select `api` in **Containers**, press `d`, then `y`.
- **In Podbag Desktop:** Select **Practice containers → Remove network lab-net** and confirm.
- **In the TUI:** Select `lab-net` in **Networks**, press `d`, then `y`.

```sh
podbag stop web
podbag rm web
podbag rm -f api
podbag network rm lab-net
exit
```

The temporary practice resources are removed. Training shows the module as complete.

![Training records the completed network lab](complete-en.png)

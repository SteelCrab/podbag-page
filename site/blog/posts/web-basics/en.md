---
title: "Podbag Training · Open a web server in the browser"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "A web server listens on a port inside its container."
image: gui-ports-en.png
image_alt: "Open a web server in the browser"
outline: "Training flow"
draft: false
---

A web server listens on a port inside its container. Publishing a port gives your browser an address on your computer. In this module, the address is restricted to this computer.

**Time** 10 minutes

![The browser opens 127.0.0.1:18080, which leads to port 8080 of the web server lab-web in the practice session](architecture-en-light.svg)

## Beginner course

[Run your first container](../container-basics/) → **Open a web server in the browser** → [Keep files across containers](../volume-persistence/) → [Replace and clean up a web service](../web-service-lifecycle/)

## Start the practice session

You need Podbag Desktop and the CLI, version 0.4.0 or later.

Open **Training** in Podbag Desktop and select **Open a web server in the browser**. New modules appear after **Refresh**. Run the start command it shows in your terminal.

```sh
podbag lab start web-basics
```

Continue when it shows the `training $` prompt. The practice session has its own image store, and it starts empty.

![Start the practice session](start-en.png)

To do the steps in the TUI instead of Podbag Desktop, add `--tui`.

```sh
podbag lab start web-basics --tui
```

In the TUI, press `:` to open the training shell for a command step, type `exit` to return to the TUI, and press `q` to end the session.

If the default port is already in use, use the port in Training. The command and browser address show the same port.

## Pull the image

A container runs from an image. An image holds the program and its files. The practice image store is empty, so pull the image before you run the web server.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **In Podbag Desktop:** Select **Practice containers → Pull docker.io/library/busybox:1.37.0**.
- **In the TUI:** Open **Images**, press `p`, type `docker.io/library/busybox:1.37.0` and press `Enter`.

`docker.io` is Docker Hub. Podbag checks that the image `docker.io/library/busybox:1.37.0` is stored.

![The Pull docker.io/library/busybox:1.37.0 button on Practice containers](gui-pull-en.png)

## Run the web server

Copy the command from the current step. It runs BusyBox and serves the file `/www/index.html`. It uses the image from the previous step, so nothing is downloaded again.

```sh
podbag run -d --name lab-web -p 127.0.0.1:18080:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Podbag Training" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

![Run the web server](runWeb-en.png)

## Check the port mapping in Desktop

Open **Practice containers → lab-web → View ports**. The default mapping is `127.0.0.1:18080 → 8080/tcp`. The first port belongs to your computer. The second belongs to the container.

- **In Podbag Desktop:** Select **Practice containers → lab-web → View ports**.
- **In the TUI:** Select `lab-web` in **Containers** and press `Enter`.

In a terminal, `podbag ps` shows the same mapping in its PORTS column: `127.0.0.1:18080->8080/tcp`. The step itself is done in Desktop or the TUI.

![Check the port mapping in Desktop](ports-en.png)

![Check the port mapping in Desktop](gui-ports-en.png)

## Open the page in the browser

Select **Open in browser**. The page shows **Podbag Training**. Desktop checks that the local address returns HTTP 200 and the expected text.

- **In Podbag Desktop:** Select **Open in browser**.
- **In the TUI:** Open `http://127.0.0.1:18080/` in a browser. When the page shows, press `o`.

![Open the page in the browser](browser-en.png)

![Open the page in the browser](web-browser-en.png)

## Stop the web server

`stop` stops a running container. The container is not removed. It stays with the state `exited`. Run the command, or stop it in Desktop or the TUI.

```sh
podbag stop lab-web
```

- **In Podbag Desktop:** Select **Practice containers → lab-web → Stop**. The Stop button is the □ icon at the right end of the `lab-web` row.
- **In the TUI:** Select `lab-web` in **Containers** and press `x`.

Podbag checks that `lab-web` has stopped.

![The Stop the web server step shows the Desktop path and the podbag stop lab-web command](stop-en.png)

![The Stop button at the right end of the lab-web row in Practice containers](gui-stop-en.png)

## Remove the stopped container

Run the removal command in the same terminal. The next step appears when `lab-web` is gone.

```sh
podbag rm lab-web
```

- **In Podbag Desktop:** Select **Practice containers → lab-web → Remove** and confirm.
- **In the TUI:** Select `lab-web` in **Containers**, press `d`, then `y`.

![Remove the stopped container](remove-en.png)

## Finish the practice session

Run the command shown in the final step. Training records completion after the practice environment has been removed.

```sh
exit
```

![Finish the practice session](finish-en.png)

![Training shows all steps complete](complete-en.png)

[Next module · Keep files across containers](../volume-persistence/)

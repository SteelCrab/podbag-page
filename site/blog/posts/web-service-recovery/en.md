---
title: "Podbag Training · Recover a web server with logs"
date: 2026-11-25
author: team
categories: [how-to]
tags: [cli, containers, desktop, logs, training]
summary: "Use the startup logs to find a missing setting, then confirm the recovered service responds."
image: logs-step-en.png
image_alt: "Training shows the command for reading the startup log"
outline: "Training flow"
draft: false
---

A web server can exit as soon as its startup script checks a required setting. In this module, you find the missing setting in the container logs and verify the repair in your browser.

**Time** 10–15 minutes. This module follows [Replace and clean up a web service](../web-service-lifecycle/).

![The first lab-web exits because SITE_TITLE is missing and its log says so; the second lab-web gets the setting and serves 127.0.0.1:18082](architecture-en-light.svg)

## Start the module

You need Podbag Desktop and the CLI, version 0.4.0 or later.

Open **Training** in Podbag Desktop and select **Recover a web server with logs**. New modules appear after **Refresh**. Run the start command it shows in your terminal.

```sh
podbag lab start web-service-recovery
```

Continue when it shows the `training $` prompt. The practice session has its own image store, and it starts empty.

![Training lists the recovery steps and shows the start command](start-en.png)

To do the steps in the TUI instead of Podbag Desktop, add `--tui`.

```sh
podbag lab start web-service-recovery --tui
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

## Run the server and inspect the failure

Copy the command from Training. The server starts in the background and checks for the `SITE_TITLE` environment variable. The startup script exits with code `1` because this command leaves the setting unset.

```sh
podbag run -d --name lab-web --network none docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

Open **Practice containers → lab-web**. Look for `Exited (1)` in the container details. Training advances to the log step when you open this container.

- **In Podbag Desktop:** Select **Practice containers → lab-web**.
- **In the TUI:** Select `lab-web` in **Containers** and press `Enter`.

In a terminal, `podbag ps -a` shows `Exited (1)` in the STATUS column. The step itself is done in Desktop or the TUI.

![The Practice containers detail shows lab-web exited with code 1](failed-en.png)

## Read the startup log

Return to the same terminal. The log tells you which setting the process needs.

```sh
podbag logs lab-web
```

- **In Podbag Desktop:** Select **Practice containers → lab-web → Logs**.
- **In the TUI:** Select `lab-web` in **Containers** and press `l`.

![Training highlights the log command after the exited container is inspected](logs-step-en.png)

![The terminal reports SITE_TITLE is required](terminal-logs-en.png)

## Supply the missing setting

Remove the failed container to reuse its name. Then run the command shown in Training. The `-e` option sets `SITE_TITLE` inside the new container. Use the port shown in Training if the default `18082` is already in use.

```sh
podbag rm lab-web
```

- **In Podbag Desktop:** Select **Practice containers → lab-web → Remove** and confirm.
- **In the TUI:** Select `lab-web` in **Containers**, press `d`, then `y`.

```sh
podbag run -d --name lab-web -p 127.0.0.1:18082:8080 -e 'SITE_TITLE=Recovered Podbag site' docker.io/library/busybox:1.37.0 sh -c 'if [ -z "$SITE_TITLE" ]; then echo "SITE_TITLE is required" >&2; exit 1; fi; mkdir -p /www && printf "%s\n" "$SITE_TITLE" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

## Verify the repaired server

Go to **Practice containers → lab-web → View ports**. Select **Open in browser**. The page displays **Recovered Podbag site**. Podbag checks for an HTTP 200 response and the expected title.

- **In Podbag Desktop:** Select **Practice containers → lab-web → View ports**.
- **In the TUI:** Select `lab-web` in **Containers** and press `Enter`.
- **In Podbag Desktop:** Select **Open in browser**.
- **In the TUI:** Open `http://127.0.0.1:18082/` in a browser. When the page shows, press `o`.

In a terminal, `podbag ps` shows the same mapping in its PORTS column: `127.0.0.1:18082->8080/tcp`. The step itself is done in Desktop or the TUI.

![The running server details show the localhost address and browser button](ports-en.png)

![The recovered page displays Recovered Podbag site](page-en.png)

## Clean up and finish

Stop `lab-web` with `podbag stop lab-web`, or in Desktop or the TUI. Remove the container in the same terminal and end the session.

- **In Podbag Desktop:** Select **Practice containers → lab-web → Stop**. The Stop button is the □ icon at the right end of the `lab-web` row.
- **In the TUI:** Select `lab-web` in **Containers** and press `x`.
- **In Podbag Desktop:** Select **Practice containers → lab-web → Remove** and confirm.
- **In the TUI:** Select `lab-web` in **Containers**, press `d`, then `y`.

```sh
podbag stop lab-web
podbag rm lab-web
exit
```

The temporary practice resources are removed. Training shows the module as complete.

![Training records the completed recovery lab](complete-en.png)

[Next Training module · Connect two containers by name](../container-network/)

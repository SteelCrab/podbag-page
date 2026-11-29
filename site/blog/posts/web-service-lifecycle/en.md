---
title: "Podbag Training · Replace and clean up a web service"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Replace a running web service while keeping its content."
image: gui-ports-en.png
image_alt: "Replace and clean up a web service"
outline: "Training flow"
draft: false
---

Replace a running web service while keeping its content. Use the same volume and local address before and after the replacement.

**Time** 15 minutes

![site-v1 writes the page into the volume site-data and is replaced by site-v2, which serves the same page on 127.0.0.1:18081](architecture-en-light.svg)

## Beginner course

[Run your first container](../container-basics/) → [Open a web server in the browser](../web-basics/) → [Keep files across containers](../volume-persistence/) → **Replace and clean up a web service**

## Start the practice session

You need Podbag Desktop and the CLI, version 0.4.0 or later.

Open **Training** in Podbag Desktop and select **Replace and clean up a web service**. New modules appear after **Refresh**. Run the start command it shows in your terminal.

```sh
podbag lab start web-service-lifecycle
```

Continue when it shows the `training $` prompt. The practice session has its own image store, and it starts empty.

![Start the practice session](start-en.png)

To do the steps in the TUI instead of Podbag Desktop, add `--tui`.

```sh
podbag lab start web-service-lifecycle --tui
```

In the TUI, press `:` to open the training shell for a command step, type `exit` to return to the TUI, and press `q` to end the session.

If the default port is already in use, use the port in Training. The command and browser address show the same port.

## Pull the image

A practice session starts with an empty image store. The containers in this module run from `docker.io/library/busybox:1.37.0`, so pull it first.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **In Podbag Desktop:** Select **Practice containers → Pull docker.io/library/busybox:1.37.0**.
- **In the TUI:** Open **Images**, press `p`, type `docker.io/library/busybox:1.37.0` and press `Enter`.

Podbag checks that the image is stored.

![The Pull docker.io/library/busybox:1.37.0 button on Practice containers](gui-pull-en.png)

## Create the site volume

Create `site-data` to hold the web page.

```sh
podbag volume create site-data
```

- **In Podbag Desktop:** Select **Practice volumes → Create volume site-data**.
- **In the TUI:** Open **Volumes**, press `v`, type `site-data` and press `Enter`.

![Create the site volume](create-en.png)

## Start the first server

Start `site-v1`. It writes `index.html` to the volume and serves it on the published port. The default is `18081` on your computer.

```sh
podbag run -d --name site-v1 -p 127.0.0.1:18081:8080 -v site-data:/site docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "My Podbag site" > /site/index.html && exec httpd -f -p 8080 -h /site'
```

![Start the first server](runFirst-en.png)

## Check the first server ports

Select **Practice containers → site-v1 → View ports**. Check the address in the detail panel.

- **In Podbag Desktop:** Select **Practice containers → site-v1 → View ports**.
- **In the TUI:** Select `site-v1` in **Containers** and press `Enter`.

In a terminal, `podbag ps` shows the same mapping in its PORTS column: `127.0.0.1:18081->8080/tcp`. The step itself is done in Desktop or the TUI.

![Check the first server ports](ports-en.png)

![Check the first server ports](gui-ports-en.png)

## Open the first server page

Select **Open in browser**. Confirm that the page displays **My Podbag site**.

- **In Podbag Desktop:** Select **Open in browser**.
- **In the TUI:** Open `http://127.0.0.1:18081/` in a browser. When the page shows, press `o`.

![Open the first server page](browser-en.png)

![Open the first server page](web-browser-en.png)

## Stop the first server

`stop` stops a running container. The container is not removed. It stays with the state `exited`. Run the command, or stop it in Desktop or the TUI.

```sh
podbag stop site-v1
```

- **In Podbag Desktop:** Select **Practice containers → site-v1 → Stop**. The Stop button is the □ icon at the right end of the `site-v1` row.
- **In the TUI:** Select `site-v1` in **Containers** and press `x`.

Podbag checks that `site-v1` has stopped.

![Stop the first server](stop-en.png)

![Stop the first server](gui-stop-en.png)

## Remove the first server

Run the removal command. The container disappears and `site-data` stays in the practice session.

```sh
podbag rm site-v1
```

- **In Podbag Desktop:** Select **Practice containers → site-v1 → Remove** and confirm.
- **In the TUI:** Select `site-v1` in **Containers**, press `d`, then `y`.

![Remove the first server](remove-en.png)

## Start the replacement server

Start `site-v2` on the same port. Mount `site-data` read-only. The server uses the page already stored in the volume.

```sh
podbag run -d --name site-v2 -p 127.0.0.1:18081:8080 -v site-data:/site:ro docker.io/library/busybox:1.37.0 httpd -f -p 8080 -h /site
```

![Start the replacement server](runReplacement-en.png)

## Check the replacement server ports

Select **Practice containers → site-v2 → View ports**. Confirm the address matches the first server.

- **In Podbag Desktop:** Select **Practice containers → site-v2 → View ports**.
- **In the TUI:** Select `site-v2` in **Containers** and press `Enter`.

In a terminal, `podbag ps` shows the same mapping in its PORTS column: `127.0.0.1:18081->8080/tcp`. The step itself is done in Desktop or the TUI.

![Check the replacement server ports](portsReplacement-en.png)

![Check the replacement server ports](gui-ports-replacement-en.png)

## Open the replacement server page

Select **Open in browser** again. The page still displays **My Podbag site**. Desktop checks the response with a new request.

- **In Podbag Desktop:** Select **Open in browser**.
- **In the TUI:** Open `http://127.0.0.1:18081/` in a browser. When the page shows, press `o`.

![Open the replacement server page](browserReplacement-en.png)

![Open the replacement server page](web-browserReplacement-en.png)

## Stop the replacement server

`stop` stops a running container. The container is not removed. It stays with the state `exited`. Run the command, or stop it in Desktop or the TUI.

```sh
podbag stop site-v2
```

- **In Podbag Desktop:** Select **Practice containers → site-v2 → Stop**. The Stop button is the □ icon at the right end of the `site-v2` row.
- **In the TUI:** Select `site-v2` in **Containers** and press `x`.

Podbag checks that `site-v2` has stopped.

![Stop the replacement server](stopReplacement-en.png)

![Stop the replacement server](gui-stop-replacement-en.png)

## Remove the replacement server

Remove the stopped container in the same terminal.

```sh
podbag rm site-v2
```

- **In Podbag Desktop:** Select **Practice containers → site-v2 → Remove** and confirm.
- **In the TUI:** Select `site-v2` in **Containers**, press `d`, then `y`.

![Remove the replacement server](removeReplacement-en.png)

## Open the site volume details

`volume inspect` shows the volume's details, such as its name and mount point. Run the command, or open the volume in Desktop or the TUI.

```sh
podbag volume inspect site-data
```

- **In Podbag Desktop:** Select **Practice volumes → site-data**.
- **In the TUI:** Select `site-data` in **Volumes** and press `Enter`.

Podbag checks that the details name `site-data`.

![Open the site volume details](inspect-en.png)

![Open the site volume details](gui-inspect-en.png)

## Delete the site volume

`volume rm` deletes the volume and the files in it. Run the command, or delete it in Desktop or the TUI. In Desktop, confirm that the dialog names `site-data`.

```sh
podbag volume rm site-data
```

- **In Podbag Desktop:** Select **Practice volumes → site-data → Remove** and confirm.
- **In the TUI:** Select `site-data` in **Volumes**, press `d`, then `y`.

Podbag checks that `site-data` is gone.

![Delete the site volume](delete-en.png)

![Delete the site volume](gui-delete-en.png)

## Check the container list

List all containers in the practice session. The list is empty.

```sh
podbag ps -a
```

![Check the container list](checkContainers-en.png)

## Check the volume list

List the practice volumes. The list is empty.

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

[Next Training module · Recover a web server with logs](../web-service-recovery/)

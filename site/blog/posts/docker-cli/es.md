---
title: "Podbag Training · Usa la CLI de Docker con Podbag"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, desktop, docker, training]
summary: "Dirige el comando docker a Podbag, ejecuta un servidor web con él y mira el mismo contenedor en podbag y en Desktop."
outline: "Flujo de la práctica"
draft: false
---

podbag puede servir la API de Docker Engine. El comando `docker` habla con esta API, así que funciona con podbag igual que con Docker. En este módulo, ejecutas un servidor web con `docker` y lo ves en podbag y en Desktop.

**Tiempo** 10 minutos.

![El comando docker habla con la API de Docker que sirve podbag; ejecuta el contenedor web, que publica 127.0.0.1:18106](architecture-es-light.svg)

## Inicia el módulo

Necesitas Podbag Desktop y la CLI, versión 0.4.0 o posterior. También necesitas la CLI de Docker (el comando `docker`). No necesitas Docker Engine. Los pasos con la CLI de Docker funcionan en Linux y macOS. En Windows, Podbag Desktop no muestra este módulo.

Abre **Training** en Podbag Desktop y selecciona **Usa la CLI de Docker con Podbag**. Los módulos nuevos aparecen después de **Actualizar**. O ejecuta este comando en una terminal:

```sh
podbag lab start docker-cli
```

Continúa en el prompt `training $`. En esta shell, `docker` va a la sesión de práctica. La sesión sirve la API de Docker en su propio socket y apunta `DOCKER_HOST` a él. Tu otra configuración de docker no cambia.

Para hacer los pasos en la TUI en lugar de Podbag Desktop, añade `--tui`.

```sh
podbag lab start docker-cli --tui
```

En la TUI, pulsa `:` para abrir la shell de Training cuando un paso pida un comando, escribe `exit` para volver a la TUI y pulsa `q` para terminar la sesión.

## Pide su versión al motor

```sh
docker version
```

La salida tiene dos partes. `Client` es el comando docker. `Server` es el motor con el que habla. Aquí el servidor es `podbag`. Podbag busca `Server: podbag` en la salida.

## Descarga una imagen con docker

```sh
docker pull docker.io/library/busybox:1.37.0
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → Descargar docker.io/library/busybox:1.37.0**.
- **En la TUI:** Abre **Imágenes**, pulsa `p`, escribe `docker.io/library/busybox:1.37.0` y pulsa `Enter`.

El comando docker pide a podbag que descargue la imagen. podbag la descarga y la guarda en su propio almacén. Podbag comprueba que existe la imagen `busybox:1.37.0`.

## Ejecuta un servidor web con docker

Si el puerto predeterminado `18106` ya está en uso, usa el puerto que indica Training.

```sh
docker run -d --name web -p 127.0.0.1:18106:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && echo "Hello from the Docker CLI" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

Las opciones son las mismas que las de `podbag run`. Podbag comprueba que `web` está en ejecución, publica el puerto y muestra **Hello from the Docker CLI**.

## Lista los contenedores con docker

```sh
docker ps
```

La lista muestra `web` y su puerto, `127.0.0.1:18106->8080/tcp`. Podbag busca `web` en la salida.

## Lista los mismos contenedores con podbag

```sh
podbag ps
```

podbag muestra el mismo contenedor. Hay un solo motor, y `docker` y `podbag` son dos formas de usarlo. Podbag busca `web` en la salida.

## Abre la página en Desktop

Ve a **Contenedores de práctica → web → Ver puertos**. Selecciona **Abrir en el navegador**. La página muestra **Hello from the Docker CLI**. Podbag comprueba que hay una respuesta HTTP 200 y este texto.

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → web → Ver puertos**.
- **En la TUI:** Selecciona `web` en **Contenedores** y pulsa `Enter`.
- **En Podbag Desktop:** Selecciona **Abrir en el navegador**.
- **En la TUI:** Abre `http://127.0.0.1:18106/` en un navegador. Cuando se vea la página, pulsa `o`.

## Limpia y termina

Detén y elimina el contenedor con `docker`. Podbag comprueba que `web` se detiene y después que ya no existe.

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → web → Detener**. El botón Detener es el icono □ en el extremo derecho de la fila de `web`.
- **En la TUI:** Selecciona `web` en **Contenedores** y pulsa `x`.
- **En Podbag Desktop:** Selecciona **Contenedores de práctica → web → Eliminar** y confirma.
- **En la TUI:** Selecciona `web` en **Contenedores**, pulsa `d` y luego `y`.

```sh
docker stop web
docker rm web
exit
```

Se elimina la sesión de práctica temporal. Training muestra el módulo como completado.

Fuera de Training, `podbag system docker use` dirige el comando docker a podbag, y `podbag system docker restore` lo devuelve a su destino anterior. Consulta «Docker API» en la guía de uso de podbag.

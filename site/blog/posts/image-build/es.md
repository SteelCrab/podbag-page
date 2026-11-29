---
title: "Podbag Training · Crea una imagen a partir de un Dockerfile"
date: 2026-11-26
author: team
categories: [how-to]
tags: [builds, cli, desktop, images, training]
summary: "Crea una imagen a partir de un Dockerfile, vuelve a crearla con la caché y abre la página del contenedor en tu navegador."
outline: "Flujo de la práctica"
draft: false
---

Un Dockerfile es un archivo de texto con los pasos que crean una imagen. `podbag build` lo lee y crea la imagen por sí mismo, sin daemon ni BuildKit. En este módulo, creas la imagen de un pequeño servidor web, la ejecutas y abres su página.

**Tiempo** 10–15 minutos.

![podbag build crea la imagen my-site:1 a partir de la carpeta my-site; el contenedor web la ejecuta y publica 127.0.0.1:18095](architecture-es-light.svg)

## Inicia el módulo

Necesitas Podbag Desktop y la CLI, versión 0.4.0 o posterior.

Abre **Training** en Podbag Desktop y selecciona **Crea una imagen a partir de un Dockerfile**. Los módulos nuevos aparecen después de **Actualizar**. O ejecuta este comando en una terminal:

```sh
podbag lab start image-build
```

Continúa en el prompt `training $`.

Para hacer los pasos en la TUI en lugar de Podbag Desktop, añade `--tui`.

```sh
podbag lab start image-build --tui
```

En la TUI, pulsa `:` para abrir la shell de Training cuando un paso pida un comando, escribe `exit` para volver a la TUI y pulsa `q` para terminar la sesión.

La sesión pone una carpeta llamada `my-site` en el directorio de práctica. Tiene dos archivos. `index.html` es la página:

```text
Hello from my-site
```

`Dockerfile` tiene cuatro pasos:

```dockerfile
FROM docker.io/library/busybox:1.37.0
COPY index.html /www/index.html
EXPOSE 8080
CMD ["httpd", "-f", "-p", "8080", "-h", "/www"]
```

`FROM` elige la imagen base. `COPY` pone la página en la imagen. `EXPOSE` indica el puerto. `CMD` es el comando que ejecuta el contenedor.

## Descarga la imagen

Una sesión de práctica empieza con un almacén de imágenes vacío. El Dockerfile de este módulo empieza con `FROM docker.io/library/busybox:1.37.0`, así que descarga primero esa imagen base.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → Descargar docker.io/library/busybox:1.37.0**.
- **En la TUI:** Abre **Imágenes**, pulsa `p`, escribe `docker.io/library/busybox:1.37.0` y pulsa `Enter`.

Podbag comprueba que la imagen está guardada.

## Crea la imagen

```sh
podbag build -t my-site:1 my-site
```

La última palabra, `my-site`, es el contexto de build: la carpeta de la que lee `COPY`. `-t` da el nombre a la imagen. podbag usa la imagen base que descargaste y muestra cada paso. Podbag comprueba que existe la imagen `my-site:1`.

## Vuelve a crearla con la caché

Ejecuta el mismo comando otra vez.

```sh
podbag build -t my-site:1 my-site
```

podbag guarda el resultado de cada paso. No cambió nada, así que el paso `COPY` muestra `Using cache`. Podbag busca estas palabras en la salida. Si cambias `index.html`, ese paso se ejecuta de nuevo.

## Ejecuta la imagen nueva

Ejecuta un contenedor llamado `web` a partir de la imagen. Si el puerto predeterminado `18095` ya está en uso, usa el puerto que indica Training.

```sh
podbag run -d --name web -p 127.0.0.1:18095:8080 my-site:1
```

No das ningún comando. El contenedor ejecuta el `CMD` del Dockerfile. Podbag comprueba que `web` está en ejecución, publica el puerto y muestra **Hello from my-site**.

## Abre la página en Desktop

Ve a **Contenedores de práctica → web → Ver puertos**. Selecciona **Abrir en el navegador**. La página muestra **Hello from my-site**. Podbag comprueba que hay una respuesta HTTP 200 y este texto.

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → web → Ver puertos**.
- **En la TUI:** Selecciona `web` en **Contenedores** y pulsa `Enter`.
- **En Podbag Desktop:** Selecciona **Abrir en el navegador**.
- **En la TUI:** Abre `http://127.0.0.1:18095/` en un navegador. Cuando se vea la página, pulsa `o`.

En una terminal, `podbag ps` muestra la misma asignación en la columna PORTS: `127.0.0.1:18095->8080/tcp`. El paso se completa en Desktop o en la TUI.

## Limpia y termina

Detén `web` y luego elimina el contenedor y la imagen. Ejecuta los comandos en la misma terminal, o usa Desktop o la TUI.

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → web → Detener**. El botón Detener es el icono □ en el extremo derecho de la fila de `web`.
- **En la TUI:** Selecciona `web` en **Contenedores** y pulsa `x`.
- **En Podbag Desktop:** Selecciona **Contenedores de práctica → web → Eliminar** y confirma.
- **En la TUI:** Selecciona `web` en **Contenedores**, pulsa `d` y luego `y`.
- **En Podbag Desktop:** Selecciona **Contenedores de práctica → Eliminar la imagen my-site:1** y confirma.
- **En la TUI:** Selecciona `my-site:1` en **Imágenes**, pulsa `d` y luego `y`.

```sh
podbag stop web
podbag rm web
podbag rmi my-site:1
exit
```

Se elimina la sesión de práctica temporal. Training muestra el módulo como completado.

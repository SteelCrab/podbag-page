---
title: "Podbag Training · Abre un servidor web en el navegador"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Un servidor web escucha en un puerto dentro de su contenedor."
image: gui-ports-en.png
image_alt: "Abre un servidor web en el navegador"
outline: "Flujo de la práctica"
draft: false
---

Un servidor web escucha en un puerto dentro de su contenedor. Al publicar un puerto, tu navegador obtiene una dirección en tu computadora. En este módulo, esa dirección solo funciona en esta computadora.

**Tiempo** 10 minutos

![El navegador abre 127.0.0.1:18080, que lleva al puerto 8080 del servidor web lab-web en la sesión de práctica](architecture-es-light.svg)

## Curso de iniciación

[Ejecuta tu primer contenedor](../container-basics/) → **Abre un servidor web en el navegador** → [Conserva archivos entre contenedores](../volume-persistence/) → [Sustituye y limpia un servicio web](../web-service-lifecycle/)

## Inicia la sesión de práctica

Necesitas Podbag Desktop y la CLI, versión 0.4.0 o posterior.

Abre **Training** en Podbag Desktop y selecciona **Abre un servidor web en el navegador**. Los módulos nuevos aparecen después de **Actualizar**. Ejecuta en tu terminal el comando de inicio que muestra.

```sh
podbag lab start web-basics
```

Continúa cuando aparezca el prompt `training $`. La sesión de práctica tiene su propio almacén de imágenes, y empieza vacío.

![Inicia la sesión de práctica](start-en.png)

Para hacer los pasos en la TUI en lugar de Podbag Desktop, añade `--tui`.

```sh
podbag lab start web-basics --tui
```

En la TUI, pulsa `:` para abrir la shell de Training cuando un paso pida un comando, escribe `exit` para volver a la TUI y pulsa `q` para terminar la sesión.

Si el puerto predeterminado ya está en uso, usa el puerto que indica Training. El comando y la dirección del navegador muestran el mismo puerto.

## Descarga la imagen

Un contenedor se ejecuta a partir de una imagen. Una imagen contiene el programa y sus archivos. El almacén de imágenes de la práctica está vacío, así que descarga la imagen antes de ejecutar el servidor web.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → Descargar docker.io/library/busybox:1.37.0**.
- **En la TUI:** Abre **Imágenes**, pulsa `p`, escribe `docker.io/library/busybox:1.37.0` y pulsa `Enter`.

`docker.io` es Docker Hub. Podbag comprueba que la imagen `docker.io/library/busybox:1.37.0` está guardada.

![El botón Descargar docker.io/library/busybox:1.37.0 en Contenedores de práctica](gui-pull-en.png)

## Ejecuta el servidor web

Copia el comando del paso actual. Ejecuta BusyBox y sirve el archivo `/www/index.html`. Usa la imagen del paso anterior, así que no se descarga de nuevo.

```sh
podbag run -d --name lab-web -p 127.0.0.1:18080:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Podbag Training" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

![Ejecuta el servidor web](runWeb-en.png)

## Comprueba la asignación de puertos en Desktop

Abre **Contenedores de práctica → lab-web → Ver puertos**. La asignación predeterminada es `127.0.0.1:18080 → 8080/tcp`. El primer puerto es de tu computadora. El segundo es del contenedor.

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → lab-web → Ver puertos**.
- **En la TUI:** Selecciona `lab-web` en **Contenedores** y pulsa `Enter`.

En una terminal, `podbag ps` muestra la misma asignación en la columna PORTS: `127.0.0.1:18080->8080/tcp`. El paso se completa en Desktop o en la TUI.

![Comprueba la asignación de puertos en Desktop](ports-en.png)

![Comprueba la asignación de puertos en Desktop](gui-ports-en.png)

## Abre la página en el navegador

Selecciona **Abrir en el navegador**. La página muestra **Podbag Training**. Desktop comprueba que la dirección local devuelve HTTP 200 y el texto esperado.

- **En Podbag Desktop:** Selecciona **Abrir en el navegador**.
- **En la TUI:** Abre `http://127.0.0.1:18080/` en un navegador. Cuando se vea la página, pulsa `o`.

![Abre la página en el navegador](browser-en.png)

![Abre la página en el navegador](web-browser-en.png)

## Detén el servidor web

`stop` detiene un contenedor en ejecución. El contenedor no se elimina. Queda en el estado `exited`. Ejecuta el comando, o detenlo en Desktop o en la TUI.

```sh
podbag stop lab-web
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → lab-web → Detener**. El botón Detener es el icono □ en el extremo derecho de la fila de `lab-web`.
- **En la TUI:** Selecciona `lab-web` en **Contenedores** y pulsa `x`.

Podbag comprueba que `lab-web` se ha detenido.

![El paso Detén el servidor web muestra la ruta en Desktop y el comando podbag stop lab-web](stop-en.png)

![El botón Detener en el extremo derecho de la fila de lab-web en Contenedores de práctica](gui-stop-en.png)

## Elimina el contenedor detenido

Ejecuta el comando de eliminación en la misma terminal. El siguiente paso aparece cuando `lab-web` ya no existe.

```sh
podbag rm lab-web
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → lab-web → Eliminar** y confirma.
- **En la TUI:** Selecciona `lab-web` en **Contenedores**, pulsa `d` y luego `y`.

![Elimina el contenedor detenido](remove-en.png)

## Termina la sesión de práctica

Ejecuta el comando del último paso. Training registra la finalización cuando se ha eliminado el entorno de práctica.

```sh
exit
```

![Termina la sesión de práctica](finish-en.png)

![Training muestra todos los pasos completados](complete-en.png)

[Siguiente módulo · Conserva archivos entre contenedores](../volume-persistence/)

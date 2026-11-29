---
title: "Podbag Training · Conserva archivos entre contenedores"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Un volumen guarda archivos que pueden seguir existiendo después de eliminar un contenedor."
image: read-en.png
image_alt: "Conserva archivos entre contenedores"
outline: "Flujo de la práctica"
draft: false
---

Un volumen guarda archivos que pueden seguir existiendo después de eliminar un contenedor. Mira la animación y luego prueba la misma secuencia con `app-a` y `app-b`.

**Tiempo** 15 minutos

![app-a escribe note.txt en el volumen training-data y app-b lo lee; el volumen sigue ahí después de eliminar los dos contenedores](architecture-es-light.svg)

## Curso de iniciación

[Ejecuta tu primer contenedor](../container-basics/) → [Abre un servidor web en el navegador](../web-basics/) → **Conserva archivos entre contenedores** → [Sustituye y limpia un servicio web](../web-service-lifecycle/)

[![Un volumen sigue ahí cuando se sustituye el contenedor](volume-life.webp)](volume-life.mp4)

## Inicia la sesión de práctica

Necesitas Podbag Desktop y la CLI, versión 0.4.0 o posterior.

Abre **Training** en Podbag Desktop y selecciona **Conserva archivos entre contenedores**. Los módulos nuevos aparecen después de **Actualizar**. Ejecuta en tu terminal el comando de inicio que muestra.

```sh
podbag lab start volume-persistence
```

Continúa cuando aparezca el prompt `training $`. La sesión de práctica tiene su propio almacén de imágenes, y empieza vacío.

![Inicia la sesión de práctica](start-en.png)

Para hacer los pasos en la TUI en lugar de Podbag Desktop, añade `--tui`.

```sh
podbag lab start volume-persistence --tui
```

En la TUI, pulsa `:` para abrir la shell de Training cuando un paso pida un comando, escribe `exit` para volver a la TUI y pulsa `q` para terminar la sesión.

## Descarga la imagen

Una sesión de práctica empieza con un almacén de imágenes vacío. Los contenedores de este módulo se ejecutan a partir de `docker.io/library/busybox:1.37.0`, así que descárgala primero.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → Descargar docker.io/library/busybox:1.37.0**.
- **En la TUI:** Abre **Imágenes**, pulsa `p`, escribe `docker.io/library/busybox:1.37.0` y pulsa `Enter`.

Podbag comprueba que la imagen está guardada.

![El botón Descargar docker.io/library/busybox:1.37.0 en Contenedores de práctica](gui-pull-en.png)

## Crea el volumen

Crea el volumen con nombre `training-data` en la sesión de práctica.

```sh
podbag volume create training-data
```

- **En Podbag Desktop:** Selecciona **Volúmenes de práctica → Crear el volumen training-data**.
- **En la TUI:** Abre **Volúmenes**, pulsa `v`, escribe `training-data` y pulsa `Enter`.

![Crea el volumen](create-en.png)

## Escribe un archivo desde app-a

`-v training-data:/data` conecta el volumen al contenedor. El comando escribe `note.txt` y `app-a` termina.

```sh
podbag run --name app-a --network none -v training-data:/data docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "hello from app-a" > /data/note.txt'
```

![Escribe un archivo desde app-a](write-en.png)

## Elimina app-a

Elimina el contenedor detenido. El volumen sigue en la sesión de práctica.

```sh
podbag rm app-a
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → app-a → Eliminar** y confirma.
- **En la TUI:** Selecciona `app-a` en **Contenedores**, pulsa `d` y luego `y`.

![Elimina app-a](removeWriter-en.png)

## Lee el archivo desde app-b

`app-b` monta el mismo volumen. El sufijo `:ro` lo hace de solo lectura. La terminal muestra `hello from app-a`.

```sh
podbag run --name app-b --network none -v training-data:/data:ro docker.io/library/busybox:1.37.0 cat /data/note.txt
```

![Lee el archivo desde app-b](read-en.png)

![Lee el archivo desde app-b](terminal-read-en.png)

## Elimina app-b

Elimina el segundo contenedor para liberar el volumen antes de borrarlo.

```sh
podbag rm app-b
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → app-b → Eliminar** y confirma.
- **En la TUI:** Selecciona `app-b` en **Contenedores**, pulsa `d` y luego `y`.

![Elimina app-b](removeReader-en.png)

## Abre los detalles del volumen

`volume inspect` muestra los detalles del volumen, como su nombre y su punto de montaje. Ejecuta el comando, o abre el volumen en Desktop o en la TUI.

```sh
podbag volume inspect training-data
```

- **En Podbag Desktop:** Selecciona **Volúmenes de práctica → training-data**.
- **En la TUI:** Selecciona `training-data` en **Volúmenes** y pulsa `Enter`.

Podbag comprueba que los detalles nombran `training-data`.

![Abre los detalles del volumen](inspect-en.png)

![Abre los detalles del volumen](gui-inspect-en.png)

## Elimina el volumen

`volume rm` elimina el volumen y sus archivos. Ejecuta el comando, o elimínalo en Desktop o en la TUI. En Desktop, comprueba que el diálogo nombra `training-data`.

```sh
podbag volume rm training-data
```

- **En Podbag Desktop:** Selecciona **Volúmenes de práctica → training-data → Eliminar** y confirma.
- **En la TUI:** Selecciona `training-data` en **Volúmenes**, pulsa `d` y luego `y`.

Podbag comprueba que `training-data` ya no existe.

![Elimina el volumen](delete-en.png)

![Elimina el volumen](gui-delete-en.png)

## Comprueba la lista de volúmenes

Vuelve a la misma terminal. La lista de volúmenes ya no contiene `training-data`.

```sh
podbag volume ls
```

![Comprueba la lista de volúmenes](checkVolumes-en.png)

## Termina la sesión de práctica

Ejecuta el comando del último paso. Training registra la finalización cuando se ha eliminado el entorno de práctica.

```sh
exit
```

![Termina la sesión de práctica](finish-en.png)

![Training muestra todos los pasos completados](complete-en.png)

[Siguiente módulo · Sustituye y limpia un servicio web](../web-service-lifecycle/)

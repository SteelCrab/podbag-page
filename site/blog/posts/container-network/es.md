---
title: "Podbag Training · Conecta dos contenedores por su nombre"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, desktop, networks, training]
summary: "Pon dos contenedores en una red, llega a un servidor por su nombre y publica solo el contenedor que necesita un puerto."
image: call-step-en.png
image_alt: "Training muestra el comando que llama al servidor api por su nombre"
outline: "Flujo de la práctica"
draft: false
---

Los contenedores de la misma red pueden comunicarse por su nombre. En este módulo, ejecutas un servidor sin puerto publicado. Otro contenedor lo llama por su nombre, y un servidor web muestra su página en tu navegador.

**Tiempo** 10–15 minutos. Este módulo va después de [Recupera un servidor web con los registros](../web-service-recovery/).

![En la red lab-net, un contenedor de un solo uso y el servidor web llegan a api por su nombre; solo web publica un puerto, 127.0.0.1:18083](architecture-es-light.svg)

## Inicia el módulo

Necesitas Podbag Desktop y la CLI, versión 0.4.0 o posterior.

Abre **Training** en Podbag Desktop y selecciona **Conecta dos contenedores por su nombre**. Los módulos nuevos aparecen después de **Actualizar**. Ejecuta en tu terminal el comando de inicio que muestra.

```sh
podbag lab start container-network
```

Continúa cuando aparezca el prompt `training $`. La sesión de práctica tiene su propio almacén de imágenes, y empieza vacío.

![Training lista los pasos de red y muestra el comando de inicio](start-en.png)

Para hacer los pasos en la TUI en lugar de Podbag Desktop, añade `--tui`.

```sh
podbag lab start container-network --tui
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

## Crea una red y ejecuta el servidor api

Copia cada comando de Training. Primero, crea una red llamada `lab-net`.

```sh
podbag network create lab-net
```

Luego ejecuta un pequeño servidor llamado `api` en esa red. Sirve el texto `Hello from api` en el puerto `8080`. A diferencia de `web` más adelante, este comando no publica un puerto con `-p 127.0.0.1:…`. Tu computadora no puede abrir este servidor directamente.

```sh
podbag run -d --name api --network lab-net docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && printf "%s\n" "Hello from api" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

## Llama al servidor por su nombre

Ejecuta un contenedor de un solo uso en la misma red. Pide `http://api:8080/`. Podbag da a cada contenedor de `lab-net` el nombre de los demás. Así, `api` lleva al servidor. La opción `--rm` elimina este contenedor cuando termina el comando.

```sh
podbag run --rm --network lab-net docker.io/library/busybox:1.37.0 wget -qO- http://api:8080/
```

![Training resalta el comando que llama a api por su nombre](call-step-en.png)

La terminal muestra la página de `api`. Podbag comprueba esta salida.

![La terminal muestra Hello from api](terminal-call-en.png)

## Publica un servidor web que usa api

Ejecuta un segundo servidor llamado `web` en `lab-net`. Al iniciarse, obtiene la página de `api` y sirve una copia. Solo `web` publica un puerto. Si el puerto predeterminado `18083` ya está en uso, usa el puerto que indica Training.

```sh
podbag run -d --name web --network lab-net -p 127.0.0.1:18083:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && wget -qO /www/index.html http://api:8080/ && exec httpd -f -p 8080 -h /www'
```

Ve a **Contenedores de práctica → web → Ver puertos**. Selecciona **Abrir en el navegador**. La página muestra **Hello from api**. Podbag comprueba que hay una respuesta HTTP 200 y este texto.

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → web → Ver puertos**.
- **En la TUI:** Selecciona `web` en **Contenedores** y pulsa `Enter`.
- **En Podbag Desktop:** Selecciona **Abrir en el navegador**.
- **En la TUI:** Abre `http://127.0.0.1:18083/` en un navegador. Cuando se vea la página, pulsa `o`.

En una terminal, `podbag ps` muestra la misma asignación en la columna PORTS: `127.0.0.1:18083->8080/tcp`. El paso se completa en Desktop o en la TUI.

![Los detalles del servidor web muestran la dirección de localhost y el botón del navegador](ports-en.png)

![La página web muestra Hello from api](page-en.png)

## Limpia y termina

Detén `web` con `podbag stop web`, o en Desktop o en la TUI. Luego elimina los dos contenedores y la red en la misma terminal. `api` sigue en ejecución, así que `-f` lo detiene antes de eliminarlo. Una red se puede eliminar cuando ningún contenedor la usa.

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → web → Detener**. El botón Detener es el icono □ en el extremo derecho de la fila de `web`.
- **En la TUI:** Selecciona `web` en **Contenedores** y pulsa `x`.
- **En Podbag Desktop:** Selecciona **Contenedores de práctica → web → Eliminar** y confirma.
- **En la TUI:** Selecciona `web` en **Contenedores**, pulsa `d` y luego `y`.
- **En Podbag Desktop:** Selecciona **Contenedores de práctica → api → Eliminar** y confirma.
- **En la TUI:** Selecciona `api` en **Contenedores**, pulsa `d` y luego `y`.
- **En Podbag Desktop:** Selecciona **Contenedores de práctica → Eliminar la red lab-net** y confirma.
- **En la TUI:** Selecciona `lab-net` en **Redes**, pulsa `d` y luego `y`.

```sh
podbag stop web
podbag rm web
podbag rm -f api
podbag network rm lab-net
exit
```

Se eliminan los recursos temporales de la práctica. Training muestra el módulo como completado.

![Training registra la práctica de red como completada](complete-en.png)

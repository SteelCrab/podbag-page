---
title: "Podbag Training · Sustituye y limpia un servicio web"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Sustituye un servicio web en ejecución sin perder su contenido."
image: gui-ports-en.png
image_alt: "Sustituye y limpia un servicio web"
outline: "Flujo de la práctica"
draft: false
---

Sustituye un servicio web en ejecución sin perder su contenido. Usa el mismo volumen y la misma dirección local antes y después del cambio.

**Tiempo** 15 minutos

![site-v1 escribe la página en el volumen site-data y site-v2 lo sustituye y sirve la misma página en 127.0.0.1:18081](architecture-es-light.svg)

## Curso de iniciación

[Ejecuta tu primer contenedor](../container-basics/) → [Abre un servidor web en el navegador](../web-basics/) → [Conserva archivos entre contenedores](../volume-persistence/) → **Sustituye y limpia un servicio web**

## Inicia la sesión de práctica

Necesitas Podbag Desktop y la CLI, versión 0.4.0 o posterior.

Abre **Training** en Podbag Desktop y selecciona **Sustituye y limpia un servicio web**. Los módulos nuevos aparecen después de **Actualizar**. Ejecuta en tu terminal el comando de inicio que muestra.

```sh
podbag lab start web-service-lifecycle
```

Continúa cuando aparezca el prompt `training $`. La sesión de práctica tiene su propio almacén de imágenes, y empieza vacío.

![Inicia la sesión de práctica](start-en.png)

Para hacer los pasos en la TUI en lugar de Podbag Desktop, añade `--tui`.

```sh
podbag lab start web-service-lifecycle --tui
```

En la TUI, pulsa `:` para abrir la shell de Training cuando un paso pida un comando, escribe `exit` para volver a la TUI y pulsa `q` para terminar la sesión.

Si el puerto predeterminado ya está en uso, usa el puerto que indica Training. El comando y la dirección del navegador muestran el mismo puerto.

## Descarga la imagen

Una sesión de práctica empieza con un almacén de imágenes vacío. Los contenedores de este módulo se ejecutan a partir de `docker.io/library/busybox:1.37.0`, así que descárgala primero.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → Descargar docker.io/library/busybox:1.37.0**.
- **En la TUI:** Abre **Imágenes**, pulsa `p`, escribe `docker.io/library/busybox:1.37.0` y pulsa `Enter`.

Podbag comprueba que la imagen está guardada.

![El botón Descargar docker.io/library/busybox:1.37.0 en Contenedores de práctica](gui-pull-en.png)

## Crea el volumen del sitio

Crea `site-data` para guardar la página web.

```sh
podbag volume create site-data
```

- **En Podbag Desktop:** Selecciona **Volúmenes de práctica → Crear el volumen site-data**.
- **En la TUI:** Abre **Volúmenes**, pulsa `v`, escribe `site-data` y pulsa `Enter`.

![Crea el volumen del sitio](create-en.png)

## Inicia el primer servidor

Inicia `site-v1`. Escribe `index.html` en el volumen y lo sirve en el puerto publicado. El puerto predeterminado en tu computadora es `18081`.

```sh
podbag run -d --name site-v1 -p 127.0.0.1:18081:8080 -v site-data:/site docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "My Podbag site" > /site/index.html && exec httpd -f -p 8080 -h /site'
```

![Inicia el primer servidor](runFirst-en.png)

## Comprueba los puertos del primer servidor

Selecciona **Contenedores de práctica → site-v1 → Ver puertos**. Comprueba la dirección en el panel de detalles.

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → site-v1 → Ver puertos**.
- **En la TUI:** Selecciona `site-v1` en **Contenedores** y pulsa `Enter`.

En una terminal, `podbag ps` muestra la misma asignación en la columna PORTS: `127.0.0.1:18081->8080/tcp`. El paso se completa en Desktop o en la TUI.

![Comprueba los puertos del primer servidor](ports-en.png)

![Comprueba los puertos del primer servidor](gui-ports-en.png)

## Abre la página del primer servidor

Selecciona **Abrir en el navegador**. Comprueba que la página muestra **My Podbag site**.

- **En Podbag Desktop:** Selecciona **Abrir en el navegador**.
- **En la TUI:** Abre `http://127.0.0.1:18081/` en un navegador. Cuando se vea la página, pulsa `o`.

![Abre la página del primer servidor](browser-en.png)

![Abre la página del primer servidor](web-browser-en.png)

## Detén el primer servidor

`stop` detiene un contenedor en ejecución. El contenedor no se elimina. Queda en el estado `exited`. Ejecuta el comando, o detenlo en Desktop o en la TUI.

```sh
podbag stop site-v1
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → site-v1 → Detener**. El botón Detener es el icono □ en el extremo derecho de la fila de `site-v1`.
- **En la TUI:** Selecciona `site-v1` en **Contenedores** y pulsa `x`.

Podbag comprueba que `site-v1` se ha detenido.

![Detén el primer servidor](stop-en.png)

![Detén el primer servidor](gui-stop-en.png)

## Elimina el primer servidor

Ejecuta el comando de eliminación. El contenedor desaparece y `site-data` sigue en la sesión de práctica.

```sh
podbag rm site-v1
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → site-v1 → Eliminar** y confirma.
- **En la TUI:** Selecciona `site-v1` en **Contenedores**, pulsa `d` y luego `y`.

![Elimina el primer servidor](remove-en.png)

## Inicia el servidor de sustitución

Inicia `site-v2` en el mismo puerto. Monta `site-data` en modo de solo lectura. El servidor usa la página que ya está guardada en el volumen.

```sh
podbag run -d --name site-v2 -p 127.0.0.1:18081:8080 -v site-data:/site:ro docker.io/library/busybox:1.37.0 httpd -f -p 8080 -h /site
```

![Inicia el servidor de sustitución](runReplacement-en.png)

## Comprueba los puertos del servidor de sustitución

Selecciona **Contenedores de práctica → site-v2 → Ver puertos**. Comprueba que la dirección es la misma que la del primer servidor.

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → site-v2 → Ver puertos**.
- **En la TUI:** Selecciona `site-v2` en **Contenedores** y pulsa `Enter`.

En una terminal, `podbag ps` muestra la misma asignación en la columna PORTS: `127.0.0.1:18081->8080/tcp`. El paso se completa en Desktop o en la TUI.

![Comprueba los puertos del servidor de sustitución](portsReplacement-en.png)

![Comprueba los puertos del servidor de sustitución](gui-ports-replacement-en.png)

## Abre la página del servidor de sustitución

Selecciona de nuevo **Abrir en el navegador**. La página sigue mostrando **My Podbag site**. Desktop comprueba la respuesta con una solicitud nueva.

- **En Podbag Desktop:** Selecciona **Abrir en el navegador**.
- **En la TUI:** Abre `http://127.0.0.1:18081/` en un navegador. Cuando se vea la página, pulsa `o`.

![Abre la página del servidor de sustitución](browserReplacement-en.png)

![Abre la página del servidor de sustitución](web-browserReplacement-en.png)

## Detén el servidor de sustitución

`stop` detiene un contenedor en ejecución. El contenedor no se elimina. Queda en el estado `exited`. Ejecuta el comando, o detenlo en Desktop o en la TUI.

```sh
podbag stop site-v2
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → site-v2 → Detener**. El botón Detener es el icono □ en el extremo derecho de la fila de `site-v2`.
- **En la TUI:** Selecciona `site-v2` en **Contenedores** y pulsa `x`.

Podbag comprueba que `site-v2` se ha detenido.

![Detén el servidor de sustitución](stopReplacement-en.png)

![Detén el servidor de sustitución](gui-stop-replacement-en.png)

## Elimina el servidor de sustitución

Elimina el contenedor detenido en la misma terminal.

```sh
podbag rm site-v2
```

- **En Podbag Desktop:** Selecciona **Contenedores de práctica → site-v2 → Eliminar** y confirma.
- **En la TUI:** Selecciona `site-v2` en **Contenedores**, pulsa `d` y luego `y`.

![Elimina el servidor de sustitución](removeReplacement-en.png)

## Abre los detalles del volumen del sitio

`volume inspect` muestra los detalles del volumen, como su nombre y su punto de montaje. Ejecuta el comando, o abre el volumen en Desktop o en la TUI.

```sh
podbag volume inspect site-data
```

- **En Podbag Desktop:** Selecciona **Volúmenes de práctica → site-data**.
- **En la TUI:** Selecciona `site-data` en **Volúmenes** y pulsa `Enter`.

Podbag comprueba que los detalles nombran `site-data`.

![Abre los detalles del volumen del sitio](inspect-en.png)

![Abre los detalles del volumen del sitio](gui-inspect-en.png)

## Elimina el volumen del sitio

`volume rm` elimina el volumen y sus archivos. Ejecuta el comando, o elimínalo en Desktop o en la TUI. En Desktop, comprueba que el diálogo nombra `site-data`.

```sh
podbag volume rm site-data
```

- **En Podbag Desktop:** Selecciona **Volúmenes de práctica → site-data → Eliminar** y confirma.
- **En la TUI:** Selecciona `site-data` en **Volúmenes**, pulsa `d` y luego `y`.

Podbag comprueba que `site-data` ya no existe.

![Elimina el volumen del sitio](delete-en.png)

![Elimina el volumen del sitio](gui-delete-en.png)

## Comprueba la lista de contenedores

Lista todos los contenedores de la sesión de práctica. La lista está vacía.

```sh
podbag ps -a
```

![Comprueba la lista de contenedores](checkContainers-en.png)

## Comprueba la lista de volúmenes

Lista los volúmenes de práctica. La lista está vacía.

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

[Siguiente módulo de Training · Recupera un servidor web con los registros](../web-service-recovery/)

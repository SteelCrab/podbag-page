---
title: "Podbag TUI · Gestiona contenedores"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, containers]
summary: "Ejecuta un contenedor nuevo, inicia, detén y reinicia contenedores, lee sus registros, abre un shell dentro y elimínalos desde la lista Contenedores."
image: tui-logs-es.png
image_alt: "Los registros en directo del contenedor web en podbag tui"
outline: "En esta guía"
draft: false
---

La lista Contenedores muestra todos los contenedores: los que están en ejecución y los detenidos. Pulsa `1` para abrirla. Selecciona un contenedor y pulsa una tecla.

**Tiempo** 5 minutos.

## Ejecuta un contenedor

1. Pulsa `R`. La TUI pide la imagen.
2. Escribe la imagen, por ejemplo `nginx:alpine`, y pulsa `Enter`. Se abre el formulario **Ejecutar un contenedor**.
3. Configura lo que necesites: el nombre, los puertos, las variables de entorno, los volúmenes, el comando, la política de reinicio y **Eliminar al detenerse**.
4. Elige **Ejecutar contenedor**.

Si el motor no tiene la imagen, la TUI la descarga primero. Después se abren los registros del contenedor nuevo.

## Inicia, detén y reinicia

- `s` inicia el contenedor seleccionado.
- `x` lo detiene.
- `r` lo reinicia.

La línea de mensajes muestra el resultado y la columna de estado cambia. Si el motor puede pausar contenedores y cambiarles el nombre, `p` pausa o reanuda el contenedor y `n` le cambia el nombre. Solo en ese caso la ventana de teclas (`?`) muestra estas teclas.

## Lee los registros

Pulsa `l`. La TUI muestra las últimas 1.000 líneas de la salida del contenedor. Después añade las líneas nuevas a medida que llegan.

![Los registros en directo del contenedor web en podbag tui](tui-logs-es.png)

- `↑` `↓`, `PgUp` `PgDn` desplazan las líneas.
- `f` deja de seguir las líneas nuevas o vuelve a seguirlas.
- `w` ajusta las líneas largas.
- `Esc` vuelve a la lista.

## Abre un shell

Selecciona un contenedor en ejecución y pulsa `e`. La TUI ejecuta `sh` dentro del contenedor, en la misma terminal. Es lo mismo que este comando.

```sh
podbag exec -it web sh
```

Escribe `exit` para volver a la TUI. La línea de mensajes muestra cómo terminó el shell. El contenedor debe tener `sh`.

Pulsa `t` para abrir el shell en una nueva ventana de terminal. La TUI sigue abierta en esta.

## Muestra todos los detalles

`Enter` o `i` muestra todos los detalles del contenedor en JSON: su imagen, su comando, sus montajes y sus redes. Si el contenedor está en ejecución, también muestra los procesos y el uso de recursos cuando el motor los da. `Esc` vuelve atrás.

## Elimina contenedores

`d` o `Delete` elimina el contenedor seleccionado. La TUI pregunta antes. Si el contenedor está en ejecución, primero lo detiene y luego lo elimina.

![podbag tui pregunta antes de eliminar el contenedor report](tui-remove-es.png)

Pulsa `y` o `Enter` para eliminarlo. Pulsa `n` o `Esc` para conservarlo. También puedes hacer clic en **Sí** o **No**.

`c` limpia: elimina todos los contenedores detenidos. La TUI también pregunta antes.

## Siguiente

[Descarga y limpia imágenes](../tui-images/) en la lista Imágenes.

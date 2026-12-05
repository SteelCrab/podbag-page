---
title: "Podbag TUI · Inicia la TUI y lee la pantalla"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, terminal]
summary: "Abre podbag tui, lee la línea superior, las listas y los detalles, y muévete con el teclado o el ratón."
image: tui-start-es.png
image_alt: "podbag tui con las tarjetas de recursos, la lista Contenedores y los detalles del contenedor web"
outline: "En esta guía"
draft: false
---

`podbag tui` es un panel que funciona en la terminal. Muestra tus contenedores, imágenes, volúmenes y redes. Trabajas con ellos mediante teclas. No necesita ventana, así que también funciona por SSH.

**Tiempo** 5 minutos.

## Inicia la TUI

Ejecuta este comando en una terminal.

```sh
podbag tui
```

La TUI se conecta al motor de podbag. En macOS, no inicia una VM que está detenida o en **Modo de reposo**. Pulsa `V` para iniciarla. Para usar otro motor solo en esta ejecución, añade `--engine`. Los valores son `podbag`, `docker`, `podman`, `kiri`, `context:NOMBRE` y `unix:///ruta`.

```sh
podbag tui --engine docker
```

La TUI cabe en una terminal de 80×24. En una terminal ancha, muestra más: tarjetas con iconos para las cuatro listas y los detalles al lado de la lista.

## Lee la pantalla

![podbag tui con las tarjetas de recursos, la lista Contenedores y los detalles del contenedor web](tui-start-es.png)

- **Línea superior:** la versión de podbag, el motor (pulsa `E` para cambiarlo) y adónde va el comando `docker` (`docker → podbag`). A la derecha, `● live` significa que la TUI recibe los eventos del motor. `○ polling` significa que vuelve a leer las listas cada 2 segundos.
- **Tarjetas:** Contenedores, Imágenes, Volúmenes y Redes, cada una con su número de elementos. En una terminal estrecha, son pestañas.
- **Línea de la VM:** en macOS, con podbag: el estado de la VM, los contenedores en ejecución, la CPU y la memoria.
- **Botones:** las acciones principales de la lista abierta, por ejemplo **Ejecutar contenedor**, **Detener la VM** y **Actualizar**. Pulsa la tecla o haz clic en el botón.
- **Lista:** las filas de la lista abierta. La fila seleccionada aparece resaltada. En Contenedores, el estado está en verde cuando el contenedor está en ejecución.
- **Detalles:** la fila seleccionada, al lado de la lista. En una terminal estrecha, aparecen debajo de la lista.
- **Páginas:** botones para las páginas, desde **F6** Kubernetes hasta **F12** Constructores.
- **Línea de mensajes:** el resultado de la última acción, un error o la dirección del motor.
- **Línea de teclas:** las teclas de esta pantalla. Puedes hacer clic en ellas.

## Muévete

| Tecla | Qué hace |
|---|---|
| `1`–`4`, `Tab`, `←` `→` | Abre otra lista |
| `↑` `↓` o `k` `j` | Mueve una fila |
| `PgUp` `PgDn` | Mueve diez filas |
| `Home` `End` o `g` `G` | Va a la primera o a la última fila |
| `Alt+←` `Alt+→` | Vuelve atrás o adelante por las listas, los detalles y los registros que abriste |
| `/`, `Ctrl+F` o `Ctrl+K` | Busca en la lista. `Enter` mantiene la búsqueda y `Esc` la borra |
| `Enter` o `i` | Muestra todos los detalles. `Esc` vuelve atrás |
| `a` o `F2` | Abre el menú **Acciones** |
| `F5` | Actualiza |
| `N` | Muestra los resultados de las últimas 50 tareas |

La búsqueda mira los nombres, las otras columnas y los ID.

## Muestra la barra lateral

Pulsa `b`. La barra lateral muestra las cuatro listas y las páginas: **F6** Kubernetes, **F7** Migrar, **F8** Tutoriales, **F9** Ajustes, **F10** Modelos, **F11** Extensiones y **F12** Constructores. Los botones de páginas debajo de la lista desaparecen. `[` y `]` la hacen más estrecha o más ancha. La TUI recuerda tu elección. La barra lateral necesita una terminal de 56 columnas o más.

## Usa el ratón

El ratón está activado cuando se inicia la TUI. Haz clic en una tarjeta, una fila, un botón, un elemento de la barra lateral o una tecla de la línea de teclas. Haz doble clic en una fila para ver todos sus detalles. En un menú, haz doble clic en una fila para abrirla. La rueda mueve la selección. Pulsa `m` para desactivar o activar el ratón. También puedes iniciar la TUI con `podbag tui --no-mouse`.

## Muestra las teclas y sal

Pulsa `?` para ver las teclas. Cualquier tecla cierra esta ventana.

![La ventana Teclas de podbag tui](tui-help-es.png)

Pulsa `q` para salir. `Ctrl+C` también sale.

## Siguiente

[Gestiona contenedores](../tui-containers/) con las teclas de la lista Contenedores.

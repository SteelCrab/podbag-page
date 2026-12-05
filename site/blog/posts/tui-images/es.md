---
title: "Podbag TUI · Descarga y limpia imágenes"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, images, registry]
summary: "Busca una imagen en Docker Hub, descárgala de un registro, ejecútala, mira su interior y elimina las imágenes que no necesitas."
image: tui-pull-es.png
image_alt: "La ventana Descargar imagen de podbag tui con resultados de Docker Hub para nginx"
outline: "En esta guía"
draft: false
---

Pulsa `2` para abrir la lista Imágenes. Muestra el nombre de cada imagen con sus etiquetas, su tamaño y su antigüedad. Los detalles muestran su ID, sus etiquetas, los contenedores que la usan y su tamaño.

**Tiempo** 5 minutos.

![La lista Imágenes de podbag tui con la imagen nginx:alpine seleccionada, sus botones, sus etiquetas y su tamaño](tui-images-es.png)

Los botones sobre la lista son las acciones de imagen: **Descargar imagen**, **Ejecutar contenedor**, **Detalles de la imagen**, **Analizar imagen** e **Importar de Docker**. Pulsa la tecla o haz clic en el botón.

podbag puede comprimir las imágenes que ningún contenedor usa. Entonces el tamaño muestra cuánto más pequeña es la imagen, por ejemplo `3MB (−63%)`.

## Descarga una imagen

1. Pulsa `p`. Se abre la ventana **Descargar imagen**. En cualquier lista, `Ctrl+Shift+P` también la abre.
2. Escribe un nombre, por ejemplo `nginx`. En Docker Hub, los resultados aparecen después de dos letras.
3. Elige un resultado con `↑` `↓` y pulsa `Enter`. La TUI pide la etiqueta. Déjala vacía para usar `latest`.

![La ventana Descargar imagen de podbag tui con resultados de Docker Hub para nginx](tui-pull-es.png)

También puedes escribir el nombre completo con su etiqueta, por ejemplo `nginx:alpine`, y pulsar `Enter`. La línea de mensajes muestra el progreso y luego `Pulled nginx:alpine`.

## Descarga de otro registro

- `Tab` y `Shift+Tab` cambian el lugar de descarga: Docker Hub, GitHub, Amazon ECR, Quay.io, Google Artifact Registry, GitLab, Azure Container Registry u otro registro.
- `F2` abre la lista de registros. Escribe para filtrarla.
- Algunos registros necesitan un host, por ejemplo tu dirección de Amazon ECR. En ese caso, la ventana muestra una línea para el host.
- `F3` inicia sesión en el registro. El menú **Acciones** (`a`) también tiene **Iniciar sesión**: elige un registro e inicia sesión antes de descargar.

La búsqueda solo funciona en Docker Hub. Para los otros registros, escribe el nombre de la imagen.

## Ejecuta, mira el interior y analiza

- `R` abre **Ejecutar contenedor** con la imagen seleccionada. [Gestiona contenedores](../tui-containers/) muestra el formulario.
- `I` abre **Detalles de la imagen**. Muestra las etiquetas y los resúmenes de la imagen. Con podbag, también muestra los archivos y las capas: un archivo muestra la capa que lo escribió y una capa muestra los archivos que añadió o cambió.
- `S` analiza la imagen con Trivy. Instala Trivy primero. La TUI muestra los paquetes y los hallazgos por gravedad.

## Elimina imágenes

- `d` elimina la imagen seleccionada. La TUI pregunta antes.
- `c` limpia: elimina las imágenes que ningún contenedor usa. La TUI pregunta antes.

## Copia imágenes desde Docker

Cuando el motor es podbag, pulsa `M`. El menú **Acciones** (`a`) también tiene **Importar de Docker**. Muestra las imágenes de Docker. Elígelas con `Space` y pulsa `Enter`. Revisa la lista y luego la TUI las copia a podbag.

## Siguiente

[Gestiona volúmenes y redes](../tui-volumes-networks/).

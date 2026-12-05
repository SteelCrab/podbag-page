---
title: "Podbag Desktop · Descarga y gestiona imágenes"
date: 2026-11-27
author: team
categories: [how-to]
tags: [desktop, gui, images, registry]
summary: "Busca en Docker Hub, descarga de otros registros, inicia sesión, importa imágenes de Docker, mira dentro de una imagen y elimina las imágenes que no necesitas."
image: gui-pull-es.png
image_alt: "El panel Descargar imagen de Podbag Desktop con los resultados para nginx"
outline: "En esta guía"
draft: false
---

Abre **Imágenes** en la barra lateral. La lista muestra cada imagen una sola vez, por su ID. **Nombre** muestra sus nombres de repositorio y **Etiquetas** muestra sus etiquetas. La lista también muestra el ID, el tamaño y la fecha de creación. Una imagen comprimida muestra su tamaño en disco y cuánto se redujo. Consulta [Comprimir imágenes sin uso](../idle-image-compression/).

**Buscar** encuentra nombres, etiquetas, ID y digests.

![La lista Imágenes de Podbag Desktop](gui-images-es.png)

**Tiempo** 5 minutos.

## Descarga una imagen de Docker Hub

1. Haz clic en **Descargar imagen**. En cualquier página, también puedes pulsar `⌘⇧P` (`Ctrl+Shift+P` en Linux y Windows).
2. Escribe un nombre, por ejemplo `nginx`. El panel busca en Docker Hub mientras escribes.
3. Elige un resultado con `↑` `↓` y pulsa `Enter`, o haz clic en él. Después elige una etiqueta.

La primera fila descarga exactamente lo que escribiste. También puedes pegar una referencia completa, como `ghcr.io/owner/app:1.0`. El panel muestra el progreso. Cuando termina la descarga, la imagen está en la lista. `Esc` vuelve un paso atrás y luego cierra el panel.

![El panel Descargar imagen de Podbag Desktop con los resultados para nginx](gui-pull-es.png)

## Descarga de otro registro

Haz clic en el botón del registro, a la derecha del cuadro de búsqueda. Al principio muestra **Docker Hub**. El menú **Descargar de** muestra GitHub, Amazon ECR, Quay.io, Google Artifact Registry, GitLab, Azure Container Registry y muchos más. Escribe en **Buscar** para encontrar uno. Para cualquier otro registro, elige **Mi registro…** y escribe su dirección.

Algunos registros necesitan una dirección, por ejemplo `contoso.azurecr.io`. El panel la pide una vez y la recuerda.

![El menú Descargar de muestra los registros](gui-registries-es.png)

## Inicia sesión en un registro

Haz clic en **Iniciar sesión** junto a un registro en el menú **Descargar de**. Escribe tu nombre de usuario y tu contraseña o token, y haz clic en **Iniciar sesión**. Algunos registros en la nube inician sesión con su propia línea de comandos. En ese caso, el panel muestra el comando que debes ejecutar en una terminal, por ejemplo `az acr login --name <registry-name>`.

## Importa imágenes de Docker

Cuando el motor es podbag y Docker está instalado, **Imágenes** tiene **Importar de Docker**. Muestra las imágenes de Docker. Las imágenes que podbag ya tiene muestran **Ya está aquí**. Marca las imágenes que quieres y haz clic en **Copiar a podbag**. Nada cambia en Docker.

![La ventana Importar imágenes de Docker de Podbag Desktop](gui-import-es.png)

## Ejecuta una imagen

**Ejecutar** en la fila de una imagen abre el formulario para ejecutar un contenedor con esa imagen ya escrita. Consulta [Ejecuta un contenedor](../gui-containers/).

## Mira y elimina imágenes

Haz clic en una imagen para abrir sus detalles. Tienen cinco pestañas.

- **Información:** las etiquetas, el tamaño y los contenedores que usan la imagen.
- **Datos completos:** todo lo que el motor sabe de la imagen, en JSON.
- **Seguridad:** **Analizar imagen** muestra los paquetes y las vulnerabilidades conocidas. Necesita [Trivy](https://trivy.dev/).
- **Archivos:** cada archivo y su tamaño. Haz clic en un archivo para ver las imágenes que lo comparten, la capa de la que viene y el comando de compilación de esa capa.
- **Capas:** elige una capa para ver los archivos que añadió o modificó.

**Archivos** y **Capas** aparecen cuando el motor puede hacerlo. podbag puede.

![La pestaña Archivos de la imagen nginx:alpine en Podbag Desktop](gui-image-files-es.png)

**Eliminar** elimina la imagen. **Limpiar** elimina todas las imágenes que ningún contenedor usa. La app pregunta antes.

## Siguiente

[Volúmenes y redes](../gui-volumes-networks/).

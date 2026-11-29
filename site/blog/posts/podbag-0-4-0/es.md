---
title: "Podbag 0.4.0"
date: 2026-11-29
author: team
categories: [announcements]
tags: [release, desktop, training, images, networking]
summary: "Podbag Desktop ahora dibuja su propia ventana con la GPU y ejecuta contenedores desde un formulario. Los módulos de Training llegan desde podbag.dev, y podbag puede comprimir las imágenes que no usas."
image: card-es.png
image_alt: "Podbag 0.4.0"
draft: false
---

Ya está disponible Podbag 0.4.0. Podbag Desktop tiene una interfaz nueva, Training tiene 27 módulos y el motor añade compresión de imágenes, opciones de red y DNS, y BuildKit gestionado.

## Un Podbag Desktop nuevo

Podbag Desktop ahora dibuja su propia interfaz con la GPU: Metal, Direct3D 12, Vulkan u OpenGL. Ya no muestra una página web en un WebView. Para saber por qué, lee [una pantalla en GPUI y Tauri](/blog/gpui-tauri-desktop-ui/) y [portar Desktop dos veces](/blog/rust-ui-layer-vs-gpui/).

- Las páginas, los diálogos, el icono de la bandeja y los ajustes son los mismos, en los mismos 7 idiomas.
- Tus ajustes, el inicio al iniciar sesión y tus respuestas a las preguntas de la app se conservan desde 0.3.x.
- **Linux.** La app ya no necesita WebKitGTK ni libxdo. Mesa o el controlador de tu GPU dibuja la ventana.
- **Windows.** El instalador ya no descarga WebView2. Reemplaza 0.3.x en el mismo sitio, con la misma carpeta, los mismos accesos directos y el inicio al iniciar sesión.
- **macOS.** La ventana tiene una barra de título estándar. Para mover la ventana, arrastra la barra de título, no la barra de herramientas.
- Los lectores de pantalla todavía no pueden leer la ventana.

## Ejecuta un contenedor desde Desktop

Selecciona **Ejecutar contenedor** en la página **Contenedores**, o ejecuta una imagen desde la página **Imágenes**. El formulario acepta la imagen, el nombre, los puertos, las variables de entorno, los volúmenes, el comando, la política de reinicio y la opción de eliminarlo al parar. Desktop descarga la imagen si falta y abre los logs del contenedor cuando arranca. [Gestiona contenedores en Desktop](/blog/gui-containers/)

![El formulario Ejecutar un contenedor en Podbag Desktop 0.4.0, con nginx:alpine, el puerto 8080 a 80 y un volumen de solo lectura](desktop-run-es.png "Ejecuta un contenedor desde un formulario.")

También en Desktop:

- Busca en **Ajustes** por nombre.
- Configura las opciones del motor, los valores por defecto de red y DNS, los proxies de registro, las notificaciones de tareas y los builders de Buildx.
- En macOS, configura las carpetas compartidas, las carpetas sincronizadas y el disco de la VM.
- Crea un clúster Kind local y privado, y consulta las Routes de OpenShift.
- Analiza la seguridad de las imágenes, ejecuta modelos locales e instala extensiones declarativas.

## Training desde podbag.dev

Los módulos de Training ahora llegan desde el [catálogo de podbag.dev](/training/). Los módulos nuevos aparecen sin un podbag nuevo. Desktop actualiza el catálogo al arrancar, al abrir **Training** y al seleccionar **Actualizar**. `podbag lab list` también lo actualiza.

- Hay 27 módulos: contenedores, imágenes, volúmenes, redes, compilaciones, registros, Compose y más.
- Haz cada paso en Podbag Desktop o en la TUI. Cada guía muestra las dos formas. Para la TUI, ejecuta `podbag lab start <id> --tui`.
- Un módulo es un archivo de datos. podbag lo comprueba con el SHA-256 del catálogo y nunca ejecuta un comando de él.
- Sin conexión, tus módulos instalados se mantienen. Un módulo terminado sigue terminado después de una actualización.

![Un módulo de Training en Podbag Desktop 0.4.0: un paso muestra dónde hacerlo en Desktop y su comando](desktop-training-es.png "Haz un paso en Desktop o con su comando.")

## Comprime las imágenes que no usas

podbag puede comprimir las imágenes que ningún contenedor usa, archivo por archivo, con zstd. Está desactivado por defecto. En nuestra prueba, el almacén pasó de 725 MB a 337 MB. [Cómo funciona y cuánto cuesta](/blog/idle-image-compression/)

- `podbag system compression idle` lo activa. Desde entonces se comprimen las imágenes que llevan 7 días sin usarse.
- `podbag system compress` las comprime en el momento. `podbag system decompress` lo deshace.
- Un contenedor que usa una imagen comprimida la descomprime primero. Solo ese primer arranque es más lento: 1,4 s para python, frente a 30 ms.
- Podbag Desktop pregunta una vez después de la actualización y tiene un interruptor en **Ajustes**.

## Redes y DNS

- Conecta y desconecta redes en contenedores en marcha. Asigna direcciones fijas en redes bridge. Los contenedores se encuentran por nombre con el servicio DNS integrado.
- `podbag run` y `podbag create` aceptan `--add-host NAME:IP`, `--dns`, `--dns-search` y `--dns-option`, como Docker. `host-gateway` representa el host. Ahora `extra_hosts` y `dns` de Compose tienen efecto.
- En macOS, los puertos UDP publicados, como `-p 5353:53/udp`, responden en localhost, igual que los puertos TCP.

## Compilaciones y el runtime

- `podbag build` y `docker build` descargan imágenes base privadas con tu inicio de sesión en cada registro.
- En Linux nativo, activa BuildKit gestionado con `podbag build --buildkit`. Admite secretos de compilación, agentes SSH, montajes de caché, caché externa y exportaciones multiplataforma.
- Comandos de imagen nuevos: `podbag image history` y `podbag image import`.
- Usa dispositivos de Linux, GPU DRM o NVIDIA y sistemas de archivos raíz de solo lectura.
- Usa controladores de volumen NFS y de sockets Unix locales con un motor Linux con root. Envía los logs de los contenedores a syslog o journald.
- Ejecuta réplicas de servicios de Swarm en workers SSH registrados.

[Descarga Podbag 0.4.0](https://github.com/SteelCrab/podbag/releases/tag/v0.4.0)

## Instala solo la CLI

En Linux o macOS puedes usar la CLI sin Desktop. El instalador elige la compilación para tu CPU, también en un Mac con Intel. Además, verifica la suma SHA-256 del archivo descargado.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.4.0 sh
podbag --version
```

Para actualizar esta CLI más adelante, ejecuta `podbag upgrade`.

[Registro de cambios completo](https://github.com/SteelCrab/podbag/blob/v0.4.0/CHANGELOG.md#v040-2026-11-28)

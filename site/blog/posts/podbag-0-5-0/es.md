---
title: "Podbag 0.5.0"
date: 2026-12-05
author: team
categories: [announcements]
tags: [release, kubernetes, compose, tui, desktop]
summary: "Ejecuta Compose y Swarm con el comando podbag, crea un clúster Kubernetes local desde Desktop, la CLI o la TUI, y da a cada tarea de código su propio sandbox."
image: card-es.png
image_alt: "Podbag 0.5.0"
draft: false
---

Ya está disponible Podbag 0.5.0. El comando `podbag` ahora ejecuta Compose y Swarm, Desktop crea clústeres Kubernetes locales y el panel de terminal puede hacer lo mismo que Desktop. Desktop muestra qué cambió cada capa de una imagen, y el runtime de Kubernetes recibe muchas funciones nuevas.

## Compose y Swarm con el comando podbag

- `podbag compose` ejecuta Docker Compose contra Podbag en Linux y macOS. Tu contexto de `docker` no cambia. Instala antes la CLI de Docker y su complemento Compose.
- `podbag swarm init` crea un gestor de Swarm. `podbag service create` y `podbag service scale` ejecutan las réplicas como contenedores. `node`, `stack`, `secret` y `config` también funcionan.
- Los nodos de Podbag y de Docker Engine pueden ser gestores o trabajadores en el mismo Swarm. Cuando un trabajador se detiene, sus tareas se inician en otros nodos.

```sh
podbag compose up -d
podbag swarm init
podbag service create --name web --replicas 3 nginx:alpine
```

[Comandos de Compose y Swarm](/docs/cli/#swarm)

## Kubernetes local desde Desktop, la CLI o la TUI

La página **Kubernetes** ahora abre una lista de clústeres: el clúster local y los contextos de tu kubeconfig. Cada uno muestra **Conectado** o **Sin conexión**. Selecciona **Añadir clúster** para crear un clúster Kind local. Los paquetes de Desktop incluyen Kind, y en macOS el clúster se ejecuta en la VM de Podbag.

![La página Kubernetes de Podbag Desktop 0.5.0: la lista de clústeres con el estado de cada uno y el botón Añadir clúster](desktop-clusters-es.png "Todos los clústeres y su estado, en una sola página.")

- En la CLI, usa `podbag kube status`, `create`, `reset` y `delete`. En la TUI, pulsa `F6`. Los tres gestionan el mismo clúster.
- La creación continúa cuando cierras el diálogo. Ábrelo de nuevo para ver el resultado.
- Experimental: elige **Podbag** como entorno de ejecución de pods, o ejecuta `podbag kube create --runtime podbag`. Entonces `podbag cri serve` ejecuta los pods en los nodos Kind estándar, en lugar de containerd.

## Un sandbox para cada tarea de código

`podbag sandbox` copia una carpeta en un contenedor nuevo. Un agente de código puede ejecutar allí sus pruebas sin acceder a tus archivos. Por defecto, el sandbox no tiene red y recibe una CPU, 1 GiB de memoria y 256 procesos.

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

[Cómo funcionan los sandboxes](/docs/reference/#coding-task-sandboxes)

## Mira los archivos de cada capa

**Imágenes** en Desktop muestra cada imagen una sola vez, con sus nombres y etiquetas lado a lado. Abre una imagen para ver dos pestañas nuevas:

- **Archivos**: selecciona un archivo para ver su tamaño, las imágenes que lo comparten y la capa que lo añadió.
- **Capas**: selecciona una capa para ver qué archivos añadió o modificó.

![La pestaña Capas de una imagen en Podbag Desktop 0.5.0: la capa seleccionada y los archivos que añadió o modificó](desktop-layers-es.png "Qué archivos añadió o modificó cada capa.")

## El panel de terminal hace lo mismo que Desktop

`podbag tui` tiene un aspecto nuevo. Una terminal ancha muestra el número de recursos y los detalles del elemento seleccionado junto a la lista.

- Pulsa `R` para ejecutar un contenedor. En Imágenes, `I` muestra las etiquetas, los archivos y las capas de una imagen, y `S` la analiza con Trivy.
- `F10`, `F11` y `F12` abren los modelos, las extensiones y los constructores. `V` inicia o detiene la VM de Podbag.
- Consulta y busca en el catálogo de Training con `F8`. Los clics del ratón funcionan en los botones del panel y en los menús.

![La lista Imágenes de podbag tui 0.5.0 con las acciones, las etiquetas y el tamaño de la imagen seleccionada](tui-images-es.png "Acciones junto a la imagen seleccionada.")

## Runtime de Kubernetes

`podbag cri serve` recibe casi todo lo que faltaba:

- `kubectl attach -it` y `kubectl run -it`, y exec y attach por WebSocket.
- Pods con `hostUsers: false` en su propio espacio de nombres de usuario, en Linux 6.15 o posterior.
- Perfiles `Localhost` de seccomp, AppArmor y SELinux.
- Montajes `Bidirectional` y volúmenes de imagen.
- Controladores de RuntimeClass como runc o crun.
- Puntos de control con CRIU, y restauraciones desde ellos.

## Runtime y macOS

- `--device-cgroup-rule` permite dispositivos por tipo y número. Los archivos CDI de NVIDIA también funcionan.
- `podbag info` muestra el motor, sus contenedores y sus imágenes. `podbag completions` crea el autocompletado con Tab para tu shell, y el instalador lo configura para Bash, Zsh y Fish.
- En macOS, una app que solo observa eventos, como Docker Desktop, ya no mantiene encendida la VM. La VM inactiva muestra **Modo de reposo**, y el siguiente comando de contenedor la inicia.
- En macOS, la VM elige una red que el Mac no usa, y sus valores por defecto se ajustan a las CPU y la memoria del Mac.
- Desktop y la TUI hablan ruso, igual que este sitio.

## También en 0.4.1

0.4.1 salió el 30 de noviembre sin artículo.

- Busca en **Training** por el título de un módulo, el nombre de un paso o un comando.
- Mientras hay una sesión de práctica, la barra lateral muestra **En curso** junto a **Training**, y la tarjeta del módulo muestra su paso.
- **Contenedores de práctica** y **Volúmenes de práctica** se movieron debajo de **Training** en la barra lateral.

[Descarga Podbag 0.5.0](https://github.com/SteelCrab/podbag/releases/tag/v0.5.0)

## Instala solo la CLI

En Linux o macOS puedes usar la CLI sin Desktop. El instalador elige la compilación para tu CPU y verifica la descarga con su suma SHA-256.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.5.0 sh
podbag --version
```

Para actualizar esta CLI más adelante, ejecuta `podbag upgrade`.

[Registro de cambios completo](https://github.com/SteelCrab/podbag/blob/v0.5.0/CHANGELOG.md#v050-2026-12-04)

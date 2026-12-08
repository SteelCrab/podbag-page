---
title: "Diez ramas de Git comparten una copia de cada archivo común"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [git, sandboxes, storage]
summary: "En diez ramas de 300 MiB, el espacio adicional en disco bajó de 3.001,71 a 442,20 MiB. Preparar el primer lote llevó 13,11 segundos más."
image: benchmark.png
image_alt: "Disco, memoria de archivos y tiempos de preparación"
draft: false
---

PODBAG guarda una sola copia de los archivos idénticos de varias imágenes. Probamos si diez agentes podían trabajar en ramas distintas, mantener sus cambios por separado y compartir los archivos que leían.

## Cómo comparten archivos las ramas {#architecture}

En Docker montamos un árbol de trabajo de Git por contenedor. En PODBAG fijamos una instantánea de solo lectura al commit de cada rama. Los archivos con el mismo contenido y modo de Git compartían una copia. Cada entorno guardaba sus cambios en una capa privada.

![Diez árboles de trabajo y diez instantáneas que comparten archivos](architecture.png)

## Resultados con diez ramas {#results}

Cada rama contenía 285 MiB comunes y 15 MiB propios. Los diez árboles guardaron 3.000 MiB de datos. Las instantáneas guardaron los 285 MiB comunes una vez y 150 MiB de datos propios, para un total de 435 MiB.

| Medida | Docker + Git worktree | PODBAG |
| --- | ---: | ---: |
| Disco adicional con metadatos (MiB) | {{n:3001.71}} | {{n:442.20}} |
| Memoria de los archivos, PSS (MiB) | {{n:3000.0}} | {{n:434.8}} |
| Primer lote (s) | {{n:4.83}} | {{n:17.94}} |
| Recrear las mismas ramas (s) | {{n:6.79}} | {{n:0.05}} |

El espacio adicional bajó un 85,3 % y la memoria de los archivos leídos bajó un 85,5 %. Sumamos el PSS de las regiones correspondientes a esos archivos. El PSS reparte las páginas compartidas entre los procesos que las usan.

Precargamos el repositorio y la imagen en una máquina virtual Linux ARM64 con 4 vCPU, 6 GiB de RAM y ext4. Con Docker 29.5.2 y la rama de desarrollo de PODBAG 0.5.2, medimos una preparación inicial y una repetición por motor. Eliminamos los árboles y los entornos antes de repetir y conservamos la caché de instantáneas.

![Disco, memoria de archivos y tiempos de preparación](benchmark.png)

En otra prueba con 8 MiB y diez tareas de un modelo, ambas configuraciones consumieron en total 903 tokens de entrada y 163 de salida.

## Elegir la rama y recuperar los cambios {#workflow}

En Desktop, abre Git sandboxes, selecciona el repositorio con Browse y busca la rama. En la terminal, ejecuta `podbag tui` desde el repositorio y pulsa W. Las capturas de Desktop usan datos de demostración. La TUI y la CLI se ejecutaron en Linux.

![Lista de entornos en Desktop](desktop.png)

![Búsqueda de ramas en Desktop](desktop-branches.png)

![Selector de ramas en la TUI](tui.png)

La CLI permite partir del commit actual. Comprueba el parche exportado en el commit de origen. Los 20 parches de la prueba pasaron esta comprobación.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

![Sesión de la CLI](cli.png)

[Mediciones originales (JSON)](measurements.json) · [Propuesta de implementación](https://github.com/SteelCrab/podbag/pull/320)

---
title: "Podbag 0.6.0"
date: 2026-12-09
author: team
categories: [announcements]
tags: [release, git, sandboxes, terraform, desktop, tui]
summary: "Crea un sandbox por rama de Git, ejecuta Terraform con archivos compartidos del proveedor de AWS y deja que los motores de Windows y Linux entren en reposo."
image: card-es.png
image_alt: "Podbag 0.6.0"
draft: false
---

Varios agentes de programación pueden provocar conflictos cuando editan el mismo árbol de trabajo de Git. Podbag 0.6.0 ya está disponible con sandboxes basados en instantáneas de Git, operaciones de Terraform y modo de reposo del motor en Windows y Linux.

## Instantáneas de Git para espacios de trabajo por rama {#git-sandboxes}

Cada sandbox puede iniciarse desde una rama local o un commit. Los archivos versionados con contenido y modo de Git idénticos comparten almacenamiento entre instantáneas. Cada espacio de trabajo conserva sus propios cambios.

En Desktop, abre **Entornos aislados de Git** y elige **Nuevo entorno** para seleccionar un repositorio y una referencia. En el TUI, pulsa `W`. También puedes copiar la configuración MCP del espacio seleccionado para conectar un agente de programación.

![Sandboxes de Git en Podbag Desktop con una rama seleccionada](/images/git-sandboxes/desktop.png "Vista previa de desarrollo con datos de ejemplo.")

Desde un repositorio Git, crea un espacio de trabajo en HEAD, modifica un archivo y exporta el cambio como parche.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

Comprueba y aplica el parche sobre su commit base original. Conserva el repositorio para exportar el parche. La instantánea contiene los archivos versionados del commit elegido. Para cambios sin commit o submódulos, puedes usar un sandbox de directorio con `--workspace`.

En una prueba publicada de una versión de desarrollo sobre Linux ARM64 con diez ramas de 300 MiB cada una, las instantáneas ocuparon {{n:442.20}} MiB adicionales de disco. Consulta las mediciones de almacenamiento, memoria y tiempo de creación en [la prueba de diez ramas](/blog/git-sandbox-worktree-benchmark/).

## Terraform con un mirror de AWS compartido {#terraform}

Podbag ejecuta Terraform 1.10.0 en su motor. Los proyectos que seleccionan la misma versión del proveedor de AWS pueden reutilizar archivos verificados de un mirror local compartido. La vista de Terraform muestra el tamaño total de los archivos de los proyectos y el espacio asignado al mirror.

![Comandos de Terraform y uso del disco del mirror en Podbag Desktop](terraform-mirror.png "Vista previa de desarrollo con datos de ejemplo del mirror.")

Ejecuta estos comandos desde un proyecto Terraform, o abre **Terraform** en Desktop. En el TUI de Podbag, pulsa `T`.

```sh
podbag terraform init --aws-version 5.0.0
podbag terraform validate
podbag terraform plan
```

[Consulta la prueba de mirrors de proveedores de Terraform](/blog/terraform-aws-provider-mirrors/).

## Modo de reposo y TUI de Windows {#platforms}

- El motor de Windows basado en WSL y el servicio de Linux bajo demanda entran en reposo cuando están inactivos y arrancan con el siguiente comando de contenedor. Las cargas de trabajo activas mantienen el motor en marcha.
- En Windows Console Host, el TUI utiliza caracteres compatibles para los iconos, los bordes y las indicaciones de teclas.

## Actualización y descargas {#downloads}

Las dos versiones posteriores a 0.5.0 también mejoraron las actualizaciones.

- Desde 0.5.1, `podbag upgrade` comprueba juntos la CLI y cualquier Desktop instalado e instala las actualizaciones disponibles.
- 0.5.2 añadió [soporte de flake para NixOS](https://github.com/SteelCrab/podbag/blob/v0.6.0/docs/usage.md#nixos) en x86-64 y ARM64. Desktop muestra los controles de actualización cuando hay una versión más reciente.

Ejecuta los siguientes comandos para actualizar una instalación existente y comprobar la versión.

```sh
podbag upgrade
podbag --version
```

Las descargas de la CLI para Linux tienen nombres diferenciados. Los binarios glibc se compilan en Debian 12. Los binarios musl se enlazan estáticamente.

| Compilación Linux | x86-64 | ARM64 |
| --- | --- | --- |
| glibc | [podbag-x86_64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-glibc) | [podbag-aarch64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-glibc) |
| musl estático | [podbag-x86_64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-musl) | [podbag-aarch64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-musl) |

Verifica ambas compilaciones con [SHA256SUMS](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/SHA256SUMS). La CLI también está en [crates.io](https://crates.io/crates/podbag/0.6.0) y puede instalarse con `cargo install podbag --version 0.6.0 --locked`.

[Descargar Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0) · [Registro completo de cambios](https://github.com/SteelCrab/podbag/blob/v0.6.0/CHANGELOG.md#v060-2026-12-09)

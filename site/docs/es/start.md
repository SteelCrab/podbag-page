Esta guía corresponde a Podbag 0.6.1. Para empezar, ejecuta y detén un contenedor.

## Elige una interfaz {#choose}

| Interfaz | Dónde se usa | Para qué sirve |
|---|---|---|
| [Escritorio (GUI)](/docs/gui/) | Ventana de Podbag | Gestionar contenedores con botones y formularios. |
| [Línea de comandos (CLI)](/docs/cli/) | Terminal del sistema | Ejecutar comandos y automatizar tareas. |
| [Interfaz de terminal (TUI)](/docs/tui/) | `podbag tui` | Ejecutar y gestionar contenedores con el teclado o el ratón. |

Una **imagen** contiene los archivos de una aplicación. Un **contenedor** es un entorno creado a partir de una imagen. Un **volumen** conserva archivos cuando eliminas un contenedor. Una **red** permite que los contenedores se comuniquen.

## Instala Podbag {#install}

- En **Linux**, descarga el paquete de tu distribución desde la [página de instalación](/#install): `.deb` para Debian y Ubuntu, `.rpm` para Fedora o `.pkg.tar.zst` para Arch Linux. Instala el paquete de Arch con `sudo pacman -U <archivo>`. En NixOS, añade el flake del repositorio como se explica en [NixOS](/docs/reference/#nixos). El motor requiere Linux 5.12 o posterior y cgroup v2. Después de instalarlo, ejecuta `podbag check`.
- En **macOS**, Podbag solo es compatible con Apple silicon. Descarga el DMG y arrastra la aplicación a Aplicaciones. En un Mac con Intel, usa la CLI o Desktop de [Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0). Si macOS bloquea la primera apertura, elige **Abrir igualmente** para Podbag en **Ajustes del Sistema → Privacidad y seguridad**. Los contenedores se ejecutan en una máquina virtual Linux.
- La compatibilidad con **Windows** es experimental. Ejecuta `wsl --install` en PowerShell como administrador y reinicia Windows. Baja el MSI o el ejecutable para tu CPU. Si cambias el nombre del ejecutable a `podbag.exe`, ejecuta `.\podbag.exe --version` en su carpeta.

Para instalar solo la CLI en Linux o macOS, ejecuta lo siguiente. Si ya instalaste la aplicación, puedes añadir `podbag` desde **Ajustes → Comando de terminal**.

```sh
curl -fsSL https://podbag.dev/install.sh | sh
podbag --version
```

El script de instalación también configura el autocompletado con Tab para Bash, Zsh y Fish. Los paquetes de Desktop para Linux y **Ajustes → Comando de terminal** en macOS también lo hacen. Para otro shell, ejecuta `podbag completions --help`.

## Ejecuta tu primer contenedor {#first-container}

En la **GUI**, abre **Contenedores → Ejecutar un contenedor**. Usa `nginx:alpine` como imagen y `podbag-web` como nombre. Publica el puerto `8080` del equipo hacia el puerto `80` del contenedor. Inicia el contenedor, confirma los puertos en la vista de detalles y abre [localhost:8080](http://localhost:8080/) en el navegador. Cuando termines, detén y elimina el contenedor.

En la **CLI**, ejecuta estos comandos. El puerto del ejemplo solo se puede abrir desde tu equipo.

```sh
podbag run -d --name podbag-web -p 127.0.0.1:8080:80 nginx:alpine
podbag ps
curl -I http://localhost:8080/
podbag logs podbag-web
```

Después de ver la página y los registros, detén y elimina el contenedor de ejemplo.

```sh
podbag stop podbag-web
podbag rm podbag-web
```

En la **TUI**, abre `podbag tui` y pulsa `R` para abrir **Ejecutar contenedor**. Introduce `nginx:alpine` como imagen y `podbag-web` como nombre. En **Puertos**, introduce el puerto `8080` del equipo y el puerto `80` del contenedor. El contenedor nuevo se abre en sus registros. Pulsa `Esc`, elige `podbag-web` y pulsa `Enter` para ver detalles. Pulsa `x` para detener, `d` para eliminar y `?` para ver los atajos.

## Consulta los mismos recursos en cada interfaz {#engine}

Mira el motor indicado arriba en la GUI o la TUI. `podbag ps` consulta el motor Podbag. Cuando la aplicación está conectada a Docker u otro motor, muestra los recursos de ese motor. Ejecuta `podbag engine status` para ver el motor elegido. Ejecuta `podbag info` para ver la versión del motor Podbag, el número de contenedores e imágenes y el almacenamiento.

El comando `docker` tiene su propio destino. Consúltalo con `podbag system docker status`. La [guía de la CLI](/docs/cli/#docker) explica cómo cambiarlo y restaurarlo. `podbag compose` ejecuta proyectos Compose con Podbag sin cambiar ese destino. Sin el complemento Docker Compose, usa los comandos Compose integrados de Podbag.

## Siguientes pasos {#next}

- Si el puerto del equipo está ocupado, elige otro y abre la nueva dirección.
- Si el contenedor termina enseguida, consulta su estado con `podbag ps -a` y su salida con `podbag logs <nombre>`.
- Prueba [Fundamentos de contenedores](/blog/container-basics/). Los ejercicios usan un espacio separado de tus recursos.

Esta referencia resume la configuración y la compatibilidad del motor de Podbag 0.6.1. Consulta las tablas completas de API y más ejemplos en la [referencia original en inglés](https://podbag.dev/docs/reference/).

## Consulta de comandos {#commands}

La [guía de la CLI](/docs/cli/) reúne los comandos públicos y las principales opciones. Usa `podbag <comando> --help` para consultar los argumentos de tu versión. Usa `podbag vm --help` para los comandos de máquina virtual.

## Sandboxes para tareas de código {#coding-task-sandboxes}

`podbag sandbox create --name <nombre> --image <imagen>` crea un contenedor nuevo con un espacio de trabajo privado y modificable en `/workspace`: una copia de una carpeta (`--workspace <dir>`) o un commit de un repositorio Git local (`--repo`). Crea un sandbox para cada tarea. `podbag sandbox exec <nombre> -- <comando>` ejecuta allí un comando y devuelve su código de salida. El sandbox no tiene red a menos que añadas `--network`. Elimina todas las capacidades y recibe por defecto una CPU, 1 GiB de memoria y 256 procesos. La copia incluye los archivos ocultos, así que guarda los secretos fuera del directorio. `sandbox stop` conserva los archivos, `sandbox export` los escribe como archivo tar y `sandbox rm` elimina el sandbox. El directorio de origen no cambia.

### Sandboxes desde commits de Git {#sandboxes-from-git-commits}

`podbag sandbox create --name <nombre> --image <imagen> --repo <repositorio> --ref <ref>` crea un sandbox a partir del árbol de un commit de un repositorio Git local. La referencia por defecto es `HEAD`. `podbag sandbox branches --repo .` lista las ramas. `podbag sandbox list` lista los sandboxes y sus revisiones fijadas. Los archivos idénticos con el mismo modo de Git comparten almacenamiento entre instantáneas. Cada sandbox conserva sus propios cambios. La instantánea contiene los archivos con seguimiento, los bits de ejecución y los enlaces simbólicos. Los submódulos y las rutas que no son UTF-8 necesitan un sandbox de carpeta (`--workspace`). `podbag sandbox patch <nombre>` escribe las adiciones, modificaciones y eliminaciones como parche de Git con el ID del commit base. Aplícalo sobre el mismo commit base. El motor necesita Git en `PATH`; en macOS, la VM de Podbag lo proporciona. En Desktop, abre **Entornos aislados de Git**. En la TUI, pulsa `W` con el motor local.

Para conectar un agente de programación por MCP, elige **Copiar configuración MCP** en Desktop. También puedes ejecutar `podbag sandbox mcp --sandbox <nombre>` para un espacio de trabajo, o `podbag sandbox mcp --repo <ruta>` para que el agente también pueda listar ramas y crear espacios de trabajo. `--check` valida el destino antes de iniciar un cliente. El agente pasa los comandos como una lista `argv`. Cada ejecución devuelve el código de salida y hasta 64 KiB de stdout y otros tantos de stderr. Los espacios de trabajo nuevos usan `python:3.13-alpine` salvo que indiques `--image`, y no tienen red.

## Cómo se ejecutan los contenedores {#how-containers-run}

Cuando arranca el primer contenedor, un proceso por usuario llamado keeper gestiona los registros y las salidas. Se cierra 10 segundos después del último contenedor por defecto. Los contenedores se aíslan mediante espacios de nombres de Linux. Sin root también se usa un espacio de nombres de usuario.

Usa `--restart` con `no`, `always`, `unless-stopped` u `on-failure[:máximo]`. Para comprobar el estado del contenedor, usa `--health-cmd` y sus opciones de intervalo, espera y reintentos. `--no-healthcheck` desactiva la comprobación de la imagen. La comprobación de salud y el reinicio son funciones independientes.

`podbag logs` lee la copia local. Con `--log-driver=syslog` o `--log-driver=journald`, el motor también reenvía las nuevas líneas. El destino debe ser accesible desde el equipo o la VM del motor.

## Almacenamiento y compresión de imágenes {#images}

Las imágenes comparten los archivos de contenido idéntico. En Linux con root y el soporte del kernel adecuado, el motor presenta los archivos mediante EROFS y composefs. En otros casos puede usar árboles de enlaces duros. `podbag system verify` comprueba los hashes de los archivos.

La compresión automática está desactivada por defecto. Actívala con `podbag system compression idle --after 7d`. Se excluyen las imágenes a las que hace referencia un contenedor. Usa `system compress` para comprimir y `system decompress <imagen>` para descomprimir antes del siguiente uso. La primera creación de un contenedor con una imagen comprimida tarda lo que dure la descompresión.

## Registros de imágenes {#registries}

`podbag login <servidor>` y `logout` comparten credenciales con la CLI de Docker. Usa `--password-stdin` para pasar una contraseña o un token. Descarga con `pull`. Para subir, asigna con `tag` un nombre que incluya el registro de destino y ejecuta `push`.

### Proxies de registro {#registry-proxies}

En Linux o macOS, selecciona el motor Podbag local y abre el ajuste de proxies de registro. Puedes heredar el entorno del motor, conectar directamente o introducir un proxy HTTP(S). La URL del proxy debe ir sin credenciales. En macOS, el proxy debe ser accesible desde la VM. Las aplicaciones del contenedor y BuildKit configuran sus propios proxies.

## Compilación de imágenes {#builds}

`podbag build -t app:1 .` usa el Dockerfile del directorio actual. Excluye entradas con `.dockerignore`, elige una etapa con `--target` y omite la caché con `--no-cache`. En Linux, `--buildkit` permite varias plataformas, salidas locales u OCI, secretos, reenvío SSH y cachés externas. `commit` guarda cambios como imagen. `export` guarda el sistema de archivos del contenedor como tar.

## Diagnóstico {#checks}

`podbag info` muestra la versión del motor, el número de contenedores por estado, el número de imágenes, el almacenamiento y los recursos del sistema. `podbag info --json` imprime el mismo informe que `GET /info` de la API de Docker. `podbag check` verifica los requisitos del equipo. `podbag check-image <imagen>` detecta programas incompatibles con la CPU o la biblioteca C. Si hay archivos dañados, `system verify --fix` elimina imágenes sin uso que los referencian. Descárgalas o cárgalas de nuevo.

## Volúmenes y controladores {#volumes}

`-v nombre:/ruta` monta un volumen con nombre, `-v /ruta` crea uno anónimo y `-v ./src:/ruta:ro` monta una carpeta de solo lectura. `--tmpfs` usa la memoria. Con `nocopy` puedes evitar la copia inicial de archivos de la imagen a un volumen local vacío. Un contenedor detenido todavía puede usar un volumen e impedir su eliminación.

Con root y el cliente NFS del kernel puedes crear un volumen NFS con `volume create --opt type=nfs`. También puedes configurar controladores de volumen Docker v1 de confianza mediante sockets Unix y elegirlos con `volume create --driver`.

## Límites de recursos y seguridad {#limits-and-security}

`--memory`, `--cpus` y `--pids-limit` aplican límites con cgroups de Linux. Sin root, hace falta la delegación de una sesión de usuario de systemd. `--read-only`, `--cap-drop` y `--security-opt no-new-privileges` ayudan a limitar permisos. `--privileged` reduce el aislamiento. Resérvalo para los contenedores que lo necesitan. Los dispositivos y las GPU requieren root en Linux y sus controladores correspondientes. `--device-cgroup-rule 'c 189:* rmw'` permite dispositivos por tipo y número, por ejemplo un dispositivo USB que conectas más tarde. Necesita un motor Linux que se ejecute como root.

## Consulta y modificación de contenedores activos {#watch-and-change-containers}

`stats` indica uso de CPU, memoria, red y disco. `top` lista procesos. Usa `pause` y `unpause` para pausarlos y reanudarlos. Usa `rename` para cambiar el nombre y `update` para modificar límites y políticas de reinicio compatibles.

## Redes {#networks}

Elige el puente predeterminado, `host`, `none` o un puente con nombre. En el mismo puente, los contenedores se encuentran por nombre y alias. Usa `-p` para publicar TCP o UDP. Para publicar solo en tu equipo, indica `127.0.0.1` como IP. `--add-host`, `--dns` y `--dns-search` configuran la resolución. `host-gateway` señala la puerta de enlace del equipo.

### Ajustes de red en Desktop {#desktop-network-settings}

Con el motor Podbag local seleccionado, abre **Ajustes → Red**. Cambia las subredes IPv4 e IPv6 predeterminadas y el DNS integrado. Las subredes se aplican al crear el puente por primera vez. El filtro DNS puede filtrar consultas A o AAAA. Los cambios rigen desde el próximo arranque del contenedor correspondiente. Un servidor DNS explícito omite el DNS integrado.

## API de Docker Engine y Compose {#docker-api}

`podbag system service` sirve la API 1.47 por un socket Unix y admite clientes desde la versión 1.24. El servicio Linux predeterminado entra en reposo tras 60 segundos sin trabajo del motor. Los contenedores en ejecución y los comandos activos lo mantienen activo, y el siguiente comando de Podbag lo despierta. Define `PODBAG_ENGINE_IDLE` en segundos antes de que se inicie (`0` desactiva el reposo). Un `--timeout` explícito cuenta el tiempo sin conexiones abiertas. `system docker use` cambia el contexto y `system docker restore` lo recupera. `DOCKER_HOST` tiene prioridad. En Windows, la CLI de Docker no puede acceder por socket al motor WSL de Podbag.

### Compose {#docker-compose}

En Linux y macOS, Podbag compila y ejecuta proyectos Compose por sí mismo. Si `docker compose version` funciona, `podbag compose` sigue usando ese complemento. Si no, usa sus comandos integrados. Ambos usan el socket de Podbag y no cambian el contexto de Docker. `PODBAG_COMPOSE_PROVIDER=native` fuerza los comandos integrados. El valor `docker` exige el complemento, necesario para `up` en primer plano. Mantén el mismo proveedor durante toda la vida de un proyecto, porque cada uno gestiona sus propios recursos. Los comandos integrados son `version`, `config`, `build`, `up`, `down`, `ps`, `logs`, `exec` y `run`. Inician el servicio Linux o la VM de macOS cuando hace falta. Combinan varios archivos `-f` y archivos de anulación, expanden variables del shell y de `.env`, y admiten `env_file`, `--env-file`, perfiles, contextos de compilación locales y remotos (archivos comprimidos HTTP(S) y URL de Git), redes y volúmenes del proyecto, comprobaciones de salud, políticas de reinicio y condiciones `depends_on`. `up -d --build` vuelve a compilar primero. `config -q` valida sin imprimir secretos. Copia archivos con `docker cp`. Los complementos de Docker, el modo PID del equipo y los rangos de puertos tienen restricciones. Comprueba las funciones de tu archivo Compose real antes de desplegar.

### buildx {#buildx}

Usa el controlador `docker-container` para ejecutar BuildKit y `--load` para cargar el resultado en el motor local. En Linux, inicia `podbag system service --buildkit` para habilitar BuildKit gestionado. Las plataformas, salidas y cachés dependen del modo de compilación.

## Motores en la GUI y la TUI {#tui-and-gui}

Ambas interfaces son clientes de la API de Docker. Se conectan a Podbag, Docker, Podman, Kiri, un contexto de Docker o un socket personalizado. Comprueba el motor antes de aplicar cambios. [Guía de escritorio](/docs/gui/) · [Guía de TUI](/docs/tui/)

### Proyectos de Terraform {#terraform-projects}

`podbag terraform init --aws-version 5.0.0`, `podbag terraform validate` y `podbag terraform plan` ejecutan Terraform en la carpeta actual o en la que indiques con `--project`. Cada proyecto recibe un espejo de solo lectura del proveedor AWS, y los proyectos reutilizan los archivos verificados. La CLI, la TUI (`T` o **Acciones → Terraform**) y Desktop (**Terraform**) comparten el mismo espejo local. Después de `init`, dos barras comparan el total de archivos del proyecto con el espacio en disco asignado al espejo. Usa `--aws-version ''`, o borra la versión en la TUI o en Desktop, para usar la instalación normal de proveedores del proyecto.

### Migración entre motores o clústeres Kubernetes {#migrate-between-engines-or-kubernetes-clusters}

Entre motores puedes copiar imágenes etiquetadas, volúmenes locales y contenedores detenidos. Comprueba si el destino tiene un recurso con el mismo nombre. Entre clústeres se admiten Pods independientes, Services, Deployments y PVC de sistema de archivos. Vuelve a crear las Routes de OpenShift en destino. Revisa la verificación al terminar.

### Clúster local de desarrollo {#local-development-cluster}

Los paquetes de Desktop incluyen Kind. Instala `kubectl` en el equipo, y la CLI de Docker en macOS. En Desktop, abre **Kubernetes** y elige **Añadir clúster**. En la TUI, pulsa `F6`. En la CLI, ejecuta `podbag kube create`. Elige la versión de Kubernetes y el número de nodos. La API escucha en la interfaz de bucle local y Podbag guarda un kubeconfig privado. En macOS, la VM de Podbag es el motor por defecto. En **Entorno de ejecución de pods**, containerd es el valor por defecto. **Podbag (experimental)** ejecuta los pods con `podbag cri serve`. Necesita la VM de Podbag en macOS o un motor Podbag con root en Linux, y cada creación descarga unos 560 MB de imágenes del sistema. Restablecer o quitar el clúster elimina sus datos.

### Análisis de seguridad de imágenes {#image-security-analysis}

Instala Trivy y abre **Seguridad → Analizar imagen**. Desktop exporta temporalmente la imagen elegida para que Trivy local la examine. El primer análisis y las actualizaciones de la base requieren red. Al finalizar, la aplicación elimina los archivos temporales.

### Extensiones de escritorio {#desktop-extensions}

Instala un manifiesto JSON en UTF-8. El formato v1 usa `apiVersion`, `id`, `name`, `version`, `description` y `content`. Puede mostrar títulos, texto, listas y código. `engineSummary` requiere un permiso independiente para mostrar el número de recursos.

### Modelos locales {#local-models}

Instala Ollama y arranca el motor desde **Modelos**. Descarga un modelo y escribe una instrucción. El motor escucha en la interfaz local. Quita el modelo de la memoria para liberarla. Detener el motor también finaliza el trabajo en curso.

## Modo Swarm {#swarm-mode}

`podbag swarm init` crea un gestor, y `podbag service create` y `podbag service scale` ejecutan réplicas como contenedores. Los nodos de Podbag y de Docker Engine pueden unirse al mismo Swarm como gestores o trabajadores. Cuando un trabajador se detiene, sus tareas se inician en otros nodos. `podbag node`, `podbag stack`, `podbag secret` y `podbag config` gestionan el resto. Las redes de servicio entre equipos y la malla de enrutamiento de entrada necesitan nodos Linux con root. `podbag swarm worker-add` sigue registrando un trabajador Linux por SSH.

## Entorno de ejecución para nodos Kubernetes {#kubernetes}

En Linux con root, ejecuta `podbag cri serve` y conecta kubelet al socket Unix de CRI. Los complementos CNI configuran la red de los Pods. Se admiten el ciclo de vida de Pods y contenedores, `kubectl logs`, `exec`, `attach -it`, las comprobaciones de salud y las estadísticas. Los Pods con `hostUsers: false` reciben su propio espacio de nombres de usuario en Linux 6.15 o posterior. También se admiten los perfiles de seccomp, AppArmor y SELinux, los montajes `Bidirectional`, los volúmenes de imagen, los controladores de RuntimeClass como runc o crun y los puntos de control de CRIU. No se admiten los puntos de control de algunos Pods ni las imágenes de puntos de control OCI.

## VM Linux en macOS {#macos}

Podbag solo es compatible con macOS en Apple silicon. Ejecuta los contenedores en una VM Linux arm64 y descarga imágenes `linux/arm64`. La VM no tiene Rosetta. En un Mac con Intel, usa Podbag 0.6.0. Controla la VM con `podbag vm start`, `stop`, `restart` y `status`. Configura CPU, memoria, tiempo de inactividad y carpetas con `vm set`. Consulta el disco con `vm storage`, amplíalo con `grow` o muévelo con `move`. La VM se apaga 60 segundos después del último contenedor. Podbag Desktop y la TUI muestran entonces **Modo de reposo**, y el siguiente comando de contenedor vuelve a iniciar la VM. Una aplicación que solo observa eventos, como Docker Desktop, no mantiene encendida la VM.

### Carpetas sincronizadas {#synchronized-shares}

Guarda el proyecto en una carpeta que ya esté compartida con la VM. Añádelo desde Ajustes o con `podbag vm sync add` y monta el volumen `podbag-sync-<nombre>`. Si ambos lados cambian el mismo archivo de forma distinta, se notifica un conflicto. Los archivos reemplazados o borrados se conservan en `.podbag-sync-recovery/` en el destino.

## WSL 2 en Windows {#windows-experimental}

El soporte es experimental. El motor Linux se ejecuta en una distribución WSL 2 propia. Las rutas se traducen a rutas de WSL. Las imágenes y volúmenes se guardan en la distribución. CPU y memoria se configuran en `.wslconfig` para todo WSL. Tras 60 segundos sin comandos de Podbag, la distribución `podbag` pasa a reposo cuando termina su trabajo. El siguiente comando del motor la vuelve a iniciar. Define `PODBAG_VM_IDLE` en segundos (`0` desactiva el reposo). Las demás distribuciones WSL siguen en ejecución. `podbag vm rm` elimina la distribución de Podbag y sus datos.

## Actualización {#update-podbag}

`podbag upgrade --check` busca una versión nueva. `podbag upgrade` actualiza la CLI y, si está instalado, el paquete de Podbag Desktop desde la misma versión publicada. Solo descarga las partes que necesitan actualizarse y las comprueba con el `SHA256SUMS` de la versión. Una instalación solo de CLI sigue siendo solo de CLI. Una CLI incluida con Desktop se actualiza con su paquete. `--check --json` también indica la versión de Desktop. Si la actualización de Desktop falla después de la de la CLI, vuelve a ejecutar el mismo comando. Actualiza Desktop desde Ajustes si lo instalaste con un paquete publicado. En macOS, una VM activa usa el motor nuevo desde el próximo arranque. En Arch Linux, instala el paquete nuevo de Desktop con `pacman -U`.

## NixOS {#nixos}

En x86-64 o ARM64, añade Podbag al flake de tu sistema:

```nix
inputs.podbag.url = "github:SteelCrab/podbag";
```

Incluye `podbag` en los argumentos de `outputs`. Añade el módulo y los ajustes a `modules` en tu configuración de `nixpkgs.lib.nixosSystem`:

```nix
modules = [
  podbag.nixosModules.default
  {
    programs.podbag.enable = true;
    programs.podbag.desktop.enable = true; # Opcional
  }
];
```

Aplícalo con `sudo nixos-rebuild switch --flake .#HOSTNAME`. El módulo instala la CLI, el autocompletado con Tab para el shell, las herramientas de red sin root y, de forma opcional, Podbag Desktop. Para actualizar, ejecuta `nix flake update podbag` y vuelve a compilar el sistema. `nix run github:SteelCrab/podbag -- --version` ejecuta la CLI por sí sola.

## Requisitos en Linux {#requirements-on-linux}

Necesitas Linux 5.12 o posterior y cgroup v2. Composefs con root requiere Linux 6.5 o posterior y EROFS. Para ejecutar sin root, comprueba `newuidmap` y `newgidmap` de `uidmap` y los rangos subordinados de UID y GID. Un puente sin root necesita `pasta` del paquete `passt`.

## AppArmor {#apparmor}

Ubuntu 24.04 y posteriores pueden restringir la creación de espacios de nombres por usuarios sin privilegios. Genera el perfil para el ejecutable con `podbag check --apparmor-profile`. El instalador oficial lo aplica cuando procede. Si cambia la ruta del ejecutable, revisa el perfil.

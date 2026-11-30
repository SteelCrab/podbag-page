Esta referencia resume la configuración y la compatibilidad del motor de Podbag 0.4.0. Consulta las tablas completas de API y más ejemplos en la [referencia original en inglés](https://podbag.dev/docs/reference/).

## Consulta de comandos {#commands}

La [guía de la CLI](/docs/cli/) reúne los comandos públicos y las principales opciones. Usa `podbag <comando> --help` para consultar los argumentos de tu versión. Usa `podbag vm --help` para los comandos de máquina virtual.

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

`podbag check` verifica los requisitos del equipo. `podbag check-image <imagen>` detecta programas incompatibles con la CPU o la biblioteca C. Si hay archivos dañados, `system verify --fix` elimina imágenes sin uso que los referencian. Descárgalas o cárgalas de nuevo.

## Volúmenes y controladores {#volumes}

`-v nombre:/ruta` monta un volumen con nombre, `-v /ruta` crea uno anónimo y `-v ./src:/ruta:ro` monta una carpeta de solo lectura. `--tmpfs` usa la memoria. Con `nocopy` puedes evitar la copia inicial de archivos de la imagen a un volumen local vacío. Un contenedor detenido todavía puede usar un volumen e impedir su eliminación.

Con root y el cliente NFS del kernel puedes crear un volumen NFS con `volume create --opt type=nfs`. También puedes configurar controladores de volumen Docker v1 de confianza mediante sockets Unix y elegirlos con `volume create --driver`.

## Límites de recursos y seguridad {#limits-and-security}

`--memory`, `--cpus` y `--pids-limit` aplican límites con cgroups de Linux. Sin root, hace falta la delegación de una sesión de usuario de systemd. `--read-only`, `--cap-drop` y `--security-opt no-new-privileges` ayudan a limitar permisos. `--privileged` reduce el aislamiento. Resérvalo para los contenedores que lo necesitan. Los dispositivos y las GPU requieren root en Linux y sus controladores correspondientes.

## Consulta y modificación de contenedores activos {#watch-and-change-containers}

`stats` indica uso de CPU, memoria, red y disco. `top` lista procesos. Usa `pause` y `unpause` para pausarlos y reanudarlos. Usa `rename` para cambiar el nombre y `update` para modificar límites y políticas de reinicio compatibles.

## Redes {#networks}

Elige el puente predeterminado, `host`, `none` o un puente con nombre. En el mismo puente, los contenedores se encuentran por nombre y alias. Usa `-p` para publicar TCP o UDP. Para publicar solo en tu equipo, indica `127.0.0.1` como IP. `--add-host`, `--dns` y `--dns-search` configuran la resolución. `host-gateway` señala la puerta de enlace del equipo.

### Ajustes de red en Desktop {#desktop-network-settings}

Con el motor Podbag local seleccionado, abre **Ajustes → Red**. Cambia las subredes IPv4 e IPv6 predeterminadas y el DNS integrado. Las subredes se aplican al crear el puente por primera vez. El filtro DNS puede filtrar consultas A o AAAA. Los cambios rigen desde el próximo arranque del contenedor correspondiente. Un servidor DNS explícito omite el DNS integrado.

## API de Docker Engine y Compose {#docker-api}

`podbag system service` sirve la API 1.47 por un socket Unix y admite clientes desde la versión 1.24. El servicio se cierra tras 60 segundos sin conexión por defecto. Usa `--timeout 0` para desactivar ese tiempo. `system docker use` cambia el contexto y `system docker restore` lo recupera. `DOCKER_HOST` tiene prioridad. En Windows, la CLI de Docker no puede acceder por socket al motor WSL de Podbag.

Se admiten los servicios básicos de Compose y las operaciones habituales de imágenes, contenedores, volúmenes y redes. Copia archivos con `docker cp`. Los complementos de Docker, el modo PID del equipo y los rangos de puertos tienen restricciones.

### buildx {#buildx}

Usa el controlador `docker-container` para ejecutar BuildKit y `--load` para cargar el resultado en el motor local. En Linux, inicia `podbag system service --buildkit` para habilitar BuildKit gestionado. Las plataformas, salidas y cachés dependen del modo de compilación.

## Motores en la GUI y la TUI {#tui-and-gui}

Ambas interfaces son clientes de la API de Docker. Se conectan a Podbag, Docker, Podman, Kiri, un contexto de Docker o un socket personalizado. Comprueba el motor antes de aplicar cambios. [Guía de escritorio](/docs/gui/) · [Guía de TUI](/docs/tui/)

### Migración entre motores o clústeres Kubernetes {#migrate-between-engines-or-kubernetes-clusters}

Entre motores puedes copiar imágenes etiquetadas, volúmenes locales y contenedores detenidos. Comprueba si el destino tiene un recurso con el mismo nombre. Entre clústeres se admiten Pods independientes, Services, Deployments y PVC de sistema de archivos. Vuelve a crear las Routes de OpenShift en destino. Revisa la verificación al terminar.

### Clúster local de desarrollo {#local-development-cluster}

Instala `kind`, `kubectl` y la CLI de Docker. Elige nodos y etiqueta en **Clúster local**. La API usa la interfaz de bucle local y un kubeconfig privado. En macOS puedes usar la VM de Podbag. En Windows usa otro motor Docker local. Restablecer o quitar el clúster elimina sus datos.

### Análisis de seguridad de imágenes {#image-security-analysis}

Instala Trivy y abre **Seguridad → Analizar imagen**. Desktop exporta temporalmente la imagen elegida para que Trivy local la examine. El primer análisis y las actualizaciones de la base requieren red. Al finalizar, la aplicación elimina los archivos temporales.

### Extensiones de escritorio {#desktop-extensions}

Instala un manifiesto JSON en UTF-8. El formato v1 usa `apiVersion`, `id`, `name`, `version`, `description` y `content`. Puede mostrar títulos, texto, listas y código. `engineSummary` requiere un permiso independiente para mostrar el número de recursos.

### Modelos locales {#local-models}

Instala Ollama y arranca el motor desde **Modelos**. Descarga un modelo y escribe una instrucción. El motor escucha en la interfaz local. Quita el modelo de la memoria para liberarla. Detener el motor también finaliza el trabajo en curso.

## Modo Swarm {#swarm-mode}

Usa `docker swarm init` y `docker service` para gestionar servicios con un gestor. Registra trabajadores Linux de confianza con `podbag swarm worker-add` por SSH. Con root, un puerto publicado puede repartir tráfico entre tareas. Sin root, se dirige a la primera. Hay límites para varios gestores, la conmutación por error y las actualizaciones graduales entre trabajadores.

## Entorno de ejecución para nodos Kubernetes {#kubernetes}

Ejecuta `podbag cri serve` como root en Linux y conecta kubelet al socket Unix de CRI. CNI configura la red de los Pods. Se admiten el ciclo de vida de Pods y contenedores, `kubectl logs`, `exec`, sondas y estadísticas. Hay restricciones para espacios de nombres de usuario, determinados perfiles de seguridad y propagación bidireccional de montajes.

## VM Linux en macOS {#macos}

Usa imágenes `linux/arm64` en Apple silicon y `linux/amd64` en Intel. Controla la VM con `podbag vm start`, `stop`, `restart` y `status`. Configura CPU, memoria, tiempo de inactividad y carpetas con `vm set`. Consulta el disco con `vm storage`, amplíalo con `grow` o muévelo con `move`.

### Carpetas sincronizadas {#synchronized-shares}

Guarda el proyecto en una carpeta que ya esté compartida con la VM. Añádelo desde Ajustes o con `podbag vm sync add` y monta el volumen `podbag-sync-<nombre>`. Si ambos lados cambian el mismo archivo de forma distinta, se notifica un conflicto. Los archivos reemplazados o borrados se conservan en `.podbag-sync-recovery/` en el destino.

## WSL 2 en Windows {#windows-experimental}

El soporte es experimental. El motor Linux se ejecuta en una distribución WSL 2 propia. Las rutas se traducen a rutas de WSL. Las imágenes y volúmenes se guardan en la distribución. CPU y memoria se configuran en `.wslconfig` para todo WSL. `podbag vm rm` elimina la distribución de Podbag y sus datos.

## Actualización {#update-podbag}

Consulta versiones con `podbag upgrade --check`. `podbag upgrade` contrasta la descarga con la suma de comprobación publicada. Actualiza Desktop desde Ajustes si lo instalaste con un paquete publicado. En macOS, una VM activa usa el motor nuevo desde el próximo arranque.

## Requisitos en Linux {#requirements-on-linux}

Necesitas Linux 5.12 o posterior y cgroup v2. Composefs con root requiere Linux 6.5 o posterior y EROFS. Para ejecutar sin root, comprueba `newuidmap` y `newgidmap` de `uidmap` y los rangos subordinados de UID y GID. Un puente sin root necesita `pasta` del paquete `passt`.

## AppArmor {#apparmor}

Ubuntu 24.04 y posteriores pueden restringir la creación de espacios de nombres por usuarios sin privilegios. Genera el perfil para el ejecutable con `podbag check --apparmor-profile`. El instalador oficial lo aplica cuando procede. Si cambia la ruta del ejecutable, revisa el perfil.

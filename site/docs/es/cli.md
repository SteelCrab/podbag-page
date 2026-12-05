Esta guía describe los comandos públicos de Podbag 0.5.0 por tarea. Escribe `podbag` antes de los comandos de las tablas. Sustituye marcadores como `<nombre>` por tus propios valores. Consulta la ayuda de la versión instalada para ver todos los argumentos y opciones.

```sh
podbag --help
podbag run --help
podbag engine list --help
podbag vm --help
```

## Ejecuta y gestiona contenedores {#containers}

| Comando | Acción |
|---|---|
| `run`, `create` | Ejecuta un contenedor nuevo o créalo sin iniciarlo. |
| `start`, `stop`, `restart` | Inicia, detén o reinicia un contenedor. `start -a` conecta su salida. `stop -t` y `restart -t` indican el tiempo de espera. |
| `ps`, `inspect`, `logs` | Consulta la lista, la configuración en JSON o la salida. `ps -a` incluye contenedores detenidos. `ps -q` muestra solo ID. `logs -f` sigue las líneas nuevas. |
| `exec` | Ejecuta un comando en un contenedor activo. Usa `-it` para un shell interactivo. Usa `-u`, `-w` y `-e` para el usuario, la carpeta de trabajo y el entorno. |
| `stats`, `top` | Consulta el uso de CPU, memoria, red y disco o lista procesos. `stats --no-stream` muestra una sola medición. |
| `pause`, `unpause`, `rename` | Pausa o reanuda procesos, o cambia el nombre del contenedor. |
| `update` | Cambia CPU, memoria, intercambio, límites de procesos, peso de E/S de bloques o política de reinicio. |
| `kill`, `rm` | Envía una señal con `kill -s <signal>` o elimina un contenedor con `rm`. `rm -v` también elimina los volúmenes anónimos conectados. |

Coloca las opciones de `run` y `create` antes del nombre de imagen.

| Tarea | Opciones |
|---|---|
| Nombre y modo de inicio | `--name`, `-d`, `-i`, `-t`, `--rm`, `--rootfs`. |
| Entorno del comando | `--entrypoint`, `-e`, `-w`, `-u`, `--hostname`. |
| Archivos | Monta volúmenes o rutas del equipo con `-v`. Usa `--tmpfs` para un sistema de archivos en memoria o `--read-only` para una raíz de solo lectura. |
| Recursos y permisos | `-m`, `--cpus`, `--pids-limit`, `--cap-add`, `--cap-drop`, `--security-opt`, `--privileged`, `--device`, `--device-cgroup-rule`, `--gpus`. Para dispositivos y GPU, comprueba los permisos de root y los controladores. |
| Red | `-p`, `--network`, `--network-alias`, `--ip`, `--ip6`, `--add-host`, `--dns`, `--dns-search`, `--dns-option`. |
| Reinicio y comprobaciones de salud | `--restart`, `--health-cmd`, `--health-interval`, `--health-timeout`, `--health-retries`, `--health-start-period`, `--health-start-interval`, `--no-healthcheck`. |
| Registros | Usa `--log-driver` con `json-file`, `syslog` o `journald`. Usa `--log-opt` para sus opciones y etiquetas. |

```sh
podbag run --rm alpine echo hello
podbag run -d --name podbag-worker -m 128m --cpus 0.5 alpine sleep 300
podbag exec podbag-worker uname -a
podbag stats --no-stream podbag-worker
podbag stop podbag-worker
podbag rm podbag-worker
```

[Reinicios y salud](/docs/reference/#how-containers-run) · [Límites y seguridad](/docs/reference/#limits-and-security)

## Imágenes, registros y compilación {#images}

| Comando | Acción |
|---|---|
| `search`, `pull`, `images`, `rmi` | Busca y descarga imágenes. Lista o elimina imágenes locales. |
| `login`, `logout`, `tag`, `push` | Entra o sal de un registro, añade nombre y etiqueta, o sube una imagen. Introduce la contraseña cuando se pida o usa `--password-stdin`. |
| `save`, `load` | Guarda y restaura imágenes y capas. Usa `save -o` o `load -i` para indicar un archivo. |
| `image import`, `image history` | Importa un tar del sistema de archivos raíz o consulta el historial de la imagen. `history --no-trunc` muestra ID y comandos completos. |
| `build` | Compila una imagen a partir de un Dockerfile. Puedes usar `-t`, `-f`, `--build-arg`, `--target`, `--no-cache`, `--pull`, `--label`, `--network` y `--quiet`. |
| `commit`, `diff`, `export` | Guarda cambios en una imagen, lista archivos modificados o exporta el sistema de archivos. Usa `export -o` para guardar un tar. Los volúmenes montados quedan fuera del archivo. |

Ejecuta estos comandos en el directorio del Dockerfile. Para salidas locales u OCI, varias plataformas, secretos, reenvío SSH o cachés externas, consulta las opciones de `build --buildkit` en Linux.

```sh
podbag build -t my-app:1 .
podbag save -o my-app.tar my-app:1
podbag load -i my-app.tar
podbag image history my-app:1
```

[Compilación y BuildKit](/docs/reference/#builds) · [Registros](/docs/reference/#registries)

## Volúmenes y redes {#storage}

- Usa `volume create`, `volume ls`, `volume inspect` y `volume rm` para crear, listar, inspeccionar o eliminar volúmenes. Usa `create --driver` y `--opt` para NFS o un controlador configurado.
- Usa `network create`, `network ls`, `network inspect` y `network rm` para gestionar redes puente. Configura `--subnet`, `--ipv6`, `--subnet6` o `--label` cuando sea necesario.
- Usa `network connect` y `network disconnect` para conectar o desconectar un contenedor de un puente secundario. Puedes añadir un alias o una IP fija. Repite `run --network` para conectar varias redes al crear el contenedor.
- Usa `-v podbag-data:/data` para montar un volumen con nombre o `-v ./src:/work:ro` para un directorio de solo lectura. Usa `-p 127.0.0.1:8080:80/tcp` para publicar un puerto TCP solo en tu equipo. Para UDP, usa `/udp`.

[Controladores de volumen](/docs/reference/#volumes) · [Red y DNS](/docs/reference/#networks)

## CLI de Docker, Compose y buildx {#docker}

En Linux y macOS, `compose` ejecuta Docker Compose contra el socket de Podbag. No cambia el contexto de `docker`. Instala antes la CLI de Docker y su complemento Compose. En Linux, ejecuta `podbag system service --timeout 0` en otra terminal o habilita su socket de systemd. En macOS, la VM de Podbag proporciona el socket.

```sh
# Ejecuta Compose desde un proyecto con compose.yaml.
podbag compose up -d
podbag compose ps
podbag compose down
```

`system service` sirve la API de Docker Engine en un socket Unix. Configura la ruta con `--socket` y el tiempo de inactividad con `--timeout`. Usa `--print-units` para generar las unidades de systemd. En Linux, `--buildkit` habilita BuildKit. `system dial-stdio` conecta el socket a la entrada y salida estándar.

```sh
podbag system docker status
podbag system docker use
docker ps
podbag system docker restore
```

`system docker use` cambia el contexto de `docker` a Podbag. Usa `restore` para volver al contexto anterior. Si `DOCKER_HOST` está definido, su dirección prevalece. Usa `docker --host <socket>` para elegir el destino de un solo comando.

Copia archivos con `docker cp`. Para archivos de imagen, Compose, compilación desde Docker y buildx, consulta la compatibilidad de la API y los controladores. [Compatibilidad con Docker](/docs/reference/#docker-api) · [Configuración de buildx](/docs/reference/#buildx)

## Cambio de motor y migración {#engines}

| Comando | Acción |
|---|---|
| `engine choices`, `engine local`, `engine status`, `engine use` | Lista los motores y las conexiones locales. Consulta o cambia el motor compartido por la GUI y la TUI. |
| `engine list`, `engine inspect`, `engine events` | Consulta listas de recursos, detalles y eventos en JSON. Usa una opción como `--target docker` para un solo comando. |
| `engine action`, `engine rename`, `engine remove`, `engine prune` | Inicia, detén, reinicia, pausa o reanuda contenedores. Cambia nombres o elimina recursos. La limpieza masiva requiere `--force`. |
| `engine create-volume`, `engine exec`, `engine logs`, `engine stats`, `engine top` | Crea un volumen, ejecuta un comando o consulta registros, uso y procesos. |
| `engine pull`, `engine search` | Descarga o busca en el motor elegido. Usa `pull --registry` para completar un nombre corto con un registro predefinido. |
| `import list`, `import images` | Lista las imágenes con etiqueta del motor de origen o copia las etiquetas elegidas. |
| `migrate` | Indica los motores de origen y destino con `--from` y `--to`. Copia una imagen, un volumen o un contenedor detenido. |

```sh
podbag engine --target docker list container
podbag migrate --from docker --to podbag image alpine:latest
```

## Sandboxes para tareas de código {#sandbox}

`sandbox` ejecuta comandos en un contenedor con su propia copia de un espacio de trabajo. Crea un sandbox para cada tarea. El sandbox no tiene red a menos que añadas `--network`. Elimina todas las capacidades. Los límites por defecto son una CPU, 1 GiB de memoria y 256 procesos.

| Comando | Acción |
|---|---|
| `sandbox create` | Copia un directorio en `/workspace` de un sandbox nuevo. Indica `--name`, `--image` y `--workspace`. Cambia los límites con `--cpus`, `--memory` y `--pids-limit`. |
| `sandbox exec` | Ejecuta un comando en el espacio de trabajo. Podbag devuelve su código de salida. Usa `--interactive` para pasar la entrada estándar. |
| `sandbox stop`, `sandbox start` | Detén un sandbox y conserva sus archivos, o vuelve a iniciarlo. |
| `sandbox export`, `sandbox rm` | Escribe el espacio de trabajo como archivo tar en la salida estándar, o elimina el sandbox. El directorio de origen no cambia. |

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox stop agent-tests
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

La copia del espacio de trabajo incluye los archivos ocultos. Guarda los secretos fuera del directorio. [Detalles del sandbox](/docs/reference/#coding-task-sandboxes)

## Swarm {#swarm}

| Comando | Acción |
|---|---|
| `swarm init`, `swarm join`, `swarm join-token`, `swarm leave` | Crea un gestor, únete a un gestor de Docker Engine o de Podbag, muestra el token de trabajador o de gestor, o sal. Un gestor necesita `leave --force`. |
| `swarm unlock`, `swarm unlock-key`, `swarm ca`, `swarm update` | Desbloquea un gestor reiniciado, muestra o rota las claves y la CA, o actualiza los ajustes del clúster. |
| `service`, `node`, `stack`, `secret`, `config` | Gestiona servicios y sus tareas, nodos, stacks, secretos y configuraciones. Añade `--help` para ver las opciones. |
| `swarm worker-add` | Da de alta un trabajador Linux con una clave SSH y una clave de host de confianza. |

```sh
podbag swarm init
podbag service create --name web --replicas 1 nginx:alpine
podbag service scale web=3
podbag service ls
podbag swarm leave --force
```

Las redes de servicio entre equipos y la malla de enrutamiento de entrada necesitan nodos Linux con root. [Modo Swarm](/docs/reference/#swarm-mode)

## Kubernetes, Training y preferencias {#tools}

| Comando | Acción |
|---|---|
| `kube status`, `kube create`, `kube reset`, `kube delete` | Gestiona el clúster Kind local que también usan Desktop y la TUI. `create --nodes` indica el número de nodos. `create --runtime podbag` deja que Podbag ejecute los pods (experimental). Restablecer y eliminar borran las cargas y los datos del clúster. |
| `kube contexts`, `kube counts`, `kube list`, `kube inspect`, `kube migrate` | Consulta contextos y recursos con `kubectl`. Copia Pods independientes, Services, Deployments y PVC de sistema de archivos. Usa `--context`, `--namespace` o `-A` para limitar el alcance de las consultas compatibles. |
| `cri serve` | Sirve un socket CRI Unix para kubelet como root en Linux. Puedes indicar el socket, las rutas del CNI, el controlador de cgroup o los controladores de RuntimeClass. |
| `lab list`, `lab install`, `lab start`, `lab remove` | Sincroniza Training, instala módulos locales, inicia prácticas aisladas o elimina un módulo y su progreso. Usa `start --tui` para abrir los módulos compatibles en la TUI. |
| `tutorial install`, `tutorial status`, `tutorial run`, `tutorial session`, `tutorial remove` | Instala, consulta, ejecuta, automatiza o elimina el ejercicio de volumen y HTTP. `run --input` lee JSON de un archivo o de la entrada estándar. `session` acepta una acción JSON por línea. |
| `settings show`, `settings language`, `settings theme`, `settings sidebar` | Consulta los ajustes del panel o cambia el idioma, tema o barra lateral de la TUI. |
| `settings startup status`, `settings startup enable`, `settings startup disable` | Consulta o configura si Desktop se abre al iniciar sesión. |
| `settings registry list`, `settings registry show`, `settings registry host` | Lista registros predefinidos y cuentas. Puedes cambiar la dirección de un registro configurable. |
| `tui` | Abre el panel de terminal. Usa `--engine`, `--settings` o `--no-mouse` según convenga. |

[Clúster local](/docs/reference/#local-development-cluster) · [Kubernetes](/docs/reference/#kubernetes) · [Atajos de TUI](/docs/tui/#keys)

## Diagnóstico, almacenamiento, actualizaciones y VM {#system}

| Comando | Acción |
|---|---|
| `info` | Muestra la versión del motor, el número de contenedores por estado, el número de imágenes, el almacenamiento y los recursos del sistema. `info --json` imprime el informe compatible con Docker. |
| `check`, `check-image` | Comprueba los requisitos del equipo y la compatibilidad de CPU y biblioteca C de los programas de una imagen. En Linux, `check --apparmor-profile` imprime un perfil. |
| `completions` | Imprime las reglas de autocompletado con Tab para un shell, como `bash`, `zsh`, `fish` o `powershell`. |
| `system df`, `system prune`, `system verify` | Muestra uso de disco, quita imágenes sin uso o verifica los hashes. `verify --fix` quita imágenes sin uso con archivos dañados. Vuelve a descargar o cargar esas imágenes. |
| `system compression`, `system compress`, `system decompress` | Consulta o cambia la compresión automática, comprime imágenes o descomprime antes del siguiente uso. Ajusta el plazo con `compression --after`. |
| `system config show`, `system config check`, `system config apply` | Lee `config.toml` como JSON, valida la configuración de la entrada estándar o guarda cambios validados. |
| `system registry-proxy`, `system network-settings` | Consulta o actualiza proxies de registro, puente predeterminado y DNS integrado. |
| `upgrade` | Actualiza la CLI desde una versión publicada. Usa `--check` para consultar y `--version` para elegir versión. |
| `vm start`, `vm stop`, `vm restart`, `vm status` | Controla el entorno Linux en macOS y Windows. Usa `status --json` para una salida legible por programas. |
| `vm logs`, `vm resources`, `vm set` (macOS) | Lee registros de consola o consulta y configura CPU, memoria, apagado por inactividad y rutas compartidas. |
| `vm sync list`, `vm sync add`, `vm sync now`, `vm sync remove` (macOS) | Lista, añade, sincroniza de inmediato o elimina carpetas sincronizadas. |
| `vm storage`, `vm storage grow`, `vm storage move` (macOS) | Inspecciona, amplía o mueve el disco de la VM. |
| `vm rm` (Windows) | Elimina la distribución WSL de Podbag y sus datos. |

[Almacenamiento y compresión](/docs/reference/#images) · [VM en macOS](/docs/reference/#macos) · [WSL en Windows](/docs/reference/#windows-experimental) · [Actualizaciones](/docs/reference/#update-podbag)

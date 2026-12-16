Это руководство описывает публичные команды Podbag 0.6.1. Добавляйте `podbag` перед командами из таблиц. Заменяйте заполнители, например `<name>`, своими значениями. Все аргументы и параметры описаны в справке установленной у вас версии.

```sh
podbag --help
podbag run --help
podbag engine list --help
podbag vm --help
```

## Запуск контейнеров и управление ими {#containers}

| Команда | Действие |
|---|---|
| `run`, `create` | Запустить новый контейнер или создать его без запуска. |
| `start`, `stop`, `restart` | Запустить, остановить или перезапустить контейнер. `start -a` подключается к его выводу. `stop -t` и `restart -t` задают время ожидания. |
| `ps`, `inspect`, `logs` | Получить список, JSON с конфигурацией или вывод. `ps -a` включает остановленные контейнеры. `ps -q` выводит только ID. `logs -f` следит за новыми строками. |
| `exec` | Выполнить команду в запущенном контейнере. Используйте `-it` для интерактивной оболочки. Используйте `-u`, `-w` и `-e`, чтобы задать пользователя, рабочий каталог и окружение. |
| `stats`, `top` | Узнать использование CPU, памяти, сети и диска или вывести список процессов. `stats --no-stream` выводит один снимок. |
| `pause`, `unpause`, `rename` | Заморозить или возобновить процессы или дать контейнеру новое имя. |
| `update` | Изменить ограничения CPU, памяти, swap, процессов, вес блочного ввода-вывода или политику перезапуска. |
| `kill`, `rm` | Отправить сигнал командой `kill -s <signal>` или удалить контейнер командой `rm`. `rm -v` также удаляет подключённые анонимные тома. |

Указывайте параметры `run` и `create` перед именем образа.

| Задача | Параметры |
|---|---|
| Имя и режим запуска | `--name`, `-d`, `-i`, `-t`, `--rm`, `--rootfs`. |
| Окружение команды | `--entrypoint`, `-e`, `-w`, `-u`, `--hostname`. |
| Файлы | Подключайте тома или пути хоста с помощью `-v`. Используйте `--tmpfs` для файловой системы в памяти или `--read-only` для корневой файловой системы только для чтения. |
| Ресурсы и права | `-m`, `--cpus`, `--pids-limit`, `--cap-add`, `--cap-drop`, `--security-opt`, `--privileged`, `--device`, `--device-cgroup-rule`, `--gpus`. Для устройств и GPU проверьте требования Linux к root и драйверам. |
| Сеть | `-p`, `--network`, `--network-alias`, `--ip`, `--ip6`, `--add-host`, `--dns`, `--dns-search`, `--dns-option`. |
| Перезапуски и проверки работоспособности | `--restart`, `--health-cmd`, `--health-interval`, `--health-timeout`, `--health-retries`, `--health-start-period`, `--health-start-interval`, `--no-healthcheck`. |
| Журналирование | Используйте `--log-driver` для `json-file`, `syslog` или `journald`. Используйте `--log-opt`, чтобы задать параметры драйвера и теги. |

```sh
podbag run --rm alpine echo hello
podbag run -d --name podbag-worker -m 128m --cpus 0.5 alpine sleep 300
podbag exec podbag-worker uname -a
podbag stats --no-stream podbag-worker
podbag stop podbag-worker
podbag rm podbag-worker
```

[Перезапуски и проверки работоспособности](/docs/reference/#how-containers-run) · [Ограничения ресурсов и безопасность](/docs/reference/#limits-and-security)

## Образы, реестры и сборка {#images}

| Команда | Действие |
|---|---|
| `search`, `pull`, `images`, `rmi` | Найти и загрузить образы. Вывести список локальных образов или удалить их. |
| `login`, `logout`, `tag`, `push` | Войти в реестр или выйти из него, добавить имя и тег или отправить образ. Введите пароль, когда появится запрос, или используйте `--password-stdin`. |
| `save`, `load` | Сохранить и восстановить образы и слои. Используйте `save -o` или `load -i`, чтобы указать файл. |
| `image import`, `image history` | Импортировать tar с корневой файловой системой или посмотреть историю образа. Используйте `history --no-trunc` для полных ID и команд. |
| `build` | Собрать образ из Dockerfile. Среди параметров: `-t`, `-f`, `--build-arg`, `--target`, `--no-cache`, `--pull`, `--label`, `--network` и `--quiet`. |
| `commit`, `diff`, `export` | Превратить изменения контейнера в образ, вывести список изменённых файлов или сохранить файловую систему. Используйте `export -o`, чтобы сохранить tar с файлами контейнера. Подключённые тома не входят в этот архив. |

Выполняйте эти команды в каталоге с Dockerfile. Для локального вывода или вывода OCI, нескольких платформ, секретов сборки, перенаправления SSH или внешних кешей смотрите флаги `build --buildkit` в Linux.

```sh
podbag build -t my-app:1 .
podbag save -o my-app.tar my-app:1
podbag load -i my-app.tar
podbag image history my-app:1
```

[Сборка и BuildKit](/docs/reference/#builds) · [Реестры](/docs/reference/#registries)

## Тома и сети {#storage}

- Используйте `volume create`, `volume ls`, `volume inspect` и `volume rm`, чтобы создавать, выводить списком, изучать или удалять тома. Используйте `create --driver` и `--opt` для NFS или настроенного драйвера томов.
- Используйте `network create`, `network ls`, `network inspect` и `network rm`, чтобы управлять сетями-мостами. При необходимости задайте `--subnet`, `--ipv6`, `--subnet6` и `--label`.
- Используйте `network connect` и `network disconnect`, чтобы подключить контейнер к дополнительному мосту или отключить его. При необходимости укажите для `connect` псевдоним или фиксированный IP. Повторите `run --network`, чтобы подключить несколько сетей при создании.
- Используйте `-v podbag-data:/data` для именованного тома или `-v ./src:/work:ro` для каталога хоста только для чтения. Используйте `-p 127.0.0.1:8080:80/tcp`, чтобы опубликовать порт TCP только для вашего компьютера. Для UDP используйте `/udp`.

[Драйверы томов](/docs/reference/#volumes) · [Сети и DNS](/docs/reference/#networks)

## Docker CLI, Compose и buildx {#docker}

В Linux и macOS `compose` запускает проекты Compose через сокет Podbag. Контекст `docker` при этом не меняется. Если `docker compose version` работает, Podbag использует плагин Docker Compose. Иначе он использует свои встроенные команды: `version`, `config`, `build`, `up`, `down`, `ps`, `logs`, `exec` и `run`. При необходимости они запускают службу Linux или ВМ macOS. Задайте `PODBAG_COMPOSE_PROVIDER=native`, чтобы использовать их, даже если Docker установлен. Для одного проекта всё время используйте один и тот же провайдер.

```sh
# Выполняйте команды Compose в проекте с compose.yaml.
export PODBAG_COMPOSE_PROVIDER=native
podbag compose config --services
podbag compose up -d --build
podbag compose ps
podbag compose logs
podbag compose down
```

`up -d --build` сначала собирает сервисы из их Dockerfile. Используйте `-f` для файлов переопределения, `--env-file` для переменных и `--profile` для необязательных сервисов. Задайте `PODBAG_COMPOSE_PROVIDER=docker`, чтобы требовать плагин Docker, например для `up` с подключением к выводу. С плагином в Linux выполните `podbag system service --timeout 0` в другом терминале или включите его сокет systemd. В macOS сокет предоставляет ВМ Podbag.

`system service` предоставляет Docker Engine API на сокете Unix. Путь задаётся параметром `--socket`. Служба Linux по умолчанию переходит в спящий режим после 60 секунд без работы движка, а следующая команда её пробуждает. Чтобы изменить это время, задайте `PODBAG_ENGINE_IDLE` в секундах (`0` отключает спящий режим). Явно заданный `--timeout` отсчитывает время без открытых подключений. Используйте `--print-units`, чтобы создать юниты systemd для активации через сокет. В Linux `--buildkit` включает сборку через BuildKit. `system dial-stdio` соединяет стандартные ввод и вывод с сокетом.

```sh
podbag system docker status
podbag system docker use
docker ps
podbag system docker restore
```

`system docker use` переключает контекст `docker` на Podbag. Используйте `restore`, чтобы вернуть предыдущий контекст. Оболочки, в которых задан `DOCKER_HOST`, сначала используют этот адрес. Для разовой цели используйте `docker --host <socket>`.

Используйте `docker cp`, чтобы копировать файлы. Проверьте поддержку API и требования к драйверам для архивов, Compose, сборки через Docker CLI и buildx. [Совместимость с Docker](/docs/reference/#docker-api) · [Подробнее о Compose](/docs/reference/#docker-compose) · [Настройка buildx](/docs/reference/#buildx)

## Переключение движков и миграция {#engines}

| Команда | Действие |
|---|---|
| `engine choices`, `engine local`, `engine status`, `engine use` | Вывести список доступных движков и локальных адресов. Узнать или изменить движок, общий для GUI и TUI. |
| `engine list`, `engine inspect`, `engine events` | Получить списки ресурсов, сведения и события в виде JSON. Используйте флаг, например `--target docker`, для одной команды. |
| `engine action`, `engine rename`, `engine remove`, `engine prune` | Запустить, остановить, перезапустить, приостановить или возобновить контейнеры. Переименовать или удалить ресурсы. Массовая очистка требует `--force`. |
| `engine create-volume`, `engine exec`, `engine logs`, `engine stats`, `engine top` | Создать том, выполнить команду или получить журналы, использование ресурсов и процессы. |
| `engine pull`, `engine search` | Загрузить образ или искать в выбранном движке. Используйте `pull --registry`, чтобы дополнить короткое имя образа готовым реестром из списка. |
| `import list`, `import images` | Вывести список образов с тегами в исходном движке или скопировать выбранные теги. |
| `migrate` | Задать исходный движок и движок назначения параметрами `--from` и `--to`. Скопировать образ, том или остановленный контейнер. |

```sh
podbag engine --target docker list container
podbag migrate --from docker --to podbag image alpine:latest
```

## Песочницы для задач по коду {#sandbox}

`sandbox` выполняет команды в контейнере с отдельной рабочей папкой, доступной для записи: копией каталога или коммитом локального репозитория Git. Создавайте одну песочницу для каждой задачи. У песочницы нет сети, если вы не добавите `--network`. Она отбрасывает все capabilities. Ограничения по умолчанию: один CPU, 1 GiB памяти и 256 процессов.

| Команда | Действие |
|---|---|
| `sandbox create` | Скопировать каталог в `/workspace` новой песочницы с помощью `--workspace`. Или начать с коммита с помощью `--repo` и `--ref` (по умолчанию `HEAD`). Задайте `--name` и `--image`. Меняйте ограничения параметрами `--cpus`, `--memory` и `--pids-limit`. |
| `sandbox branches`, `sandbox list` | Вывести список текущей и локальных веток репозитория или список песочниц и их закреплённых ревизий. Добавьте `--json` для скриптов. |
| `sandbox exec` | Выполнить команду в рабочей папке. Podbag возвращает её код выхода. Используйте `--interactive`, чтобы передать стандартный ввод. |
| `sandbox stop`, `sandbox start` | Остановить песочницу и сохранить её файлы или запустить её снова. |
| `sandbox patch` | Записать добавления, изменения и удаления песочницы Git в стандартный вывод как патч Git. |
| `sandbox export`, `sandbox rm` | Записать рабочую папку в стандартный вывод как архив tar или удалить песочницу. Исходный каталог или репозиторий не меняется. |
| `sandbox mcp` | Предоставить инструменты песочницы агенту для работы с кодом через MCP по stdio. Используйте `--sandbox <name>` для одной рабочей области или `--repo <path>`, чтобы агент мог создавать рабочие области в репозитории. `--check` сначала проверяет цель. |

```sh
podbag sandbox create --name agent-tests --image node:22 --workspace .
podbag sandbox exec agent-tests -- npm test
podbag sandbox stop agent-tests
podbag sandbox export agent-tests > agent-tests.tar
podbag sandbox rm agent-tests
```

Чтобы работать с веткой, не переключая свою рабочую копию, создайте песочницу из репозитория:

```sh
podbag sandbox branches --repo .
podbag sandbox create --name agent-git --image node:22 --repo . --ref main
podbag sandbox exec agent-git -- npm test
podbag sandbox patch agent-git > agent-git.patch
podbag sandbox rm agent-git
git apply --check agent-git.patch
```

Песочницы из одного коммита хранят одинаковые файлы в одном экземпляре. Движку нужен Git; в macOS его предоставляет ВМ Podbag. Копия каталога включает скрытые файлы, поэтому храните секреты вне этого каталога. [Подробнее о песочницах](/docs/reference/#coding-task-sandboxes) · [Песочницы Git и MCP](/docs/reference/#sandboxes-from-git-commits)

## Swarm {#swarm}

| Команда | Действие |
|---|---|
| `swarm init`, `swarm join`, `swarm join-token`, `swarm leave` | Создать управляющий узел, присоединиться к управляющему узлу Docker Engine или Podbag, показать токен рабочего или управляющего узла или выйти из Swarm. Управляющему узлу нужен `leave --force`. |
| `swarm unlock`, `swarm unlock-key`, `swarm ca`, `swarm update` | Разблокировать перезапущенный управляющий узел, показать или сменить ключи и CA или изменить настройки кластера. |
| `service`, `node`, `stack`, `secret`, `config` | Управлять сервисами и их задачами, узлами, стеками, секретами и конфигурациями. Добавьте `--help`, чтобы увидеть параметры. |
| `swarm worker-add` | Добавить рабочий узел Linux с доверенным ключом SSH и ключом хоста. |

```sh
podbag swarm init
podbag service create --name web --replicas 1 nginx:alpine
podbag service scale web=3
podbag service ls
podbag swarm leave --force
```

Сетям сервисов между хостами и ingress routing mesh нужны узлы Linux с root. [Режим Swarm](/docs/reference/#swarm-mode)

## Kubernetes, Terraform, Обучение и предпочтения {#tools}

| Команда | Действие |
|---|---|
| `kube status`, `kube create`, `kube reset`, `kube delete` | Управлять локальным кластером Kind, который используют также Desktop и TUI. `create --nodes` задаёт число узлов. `create --runtime podbag` позволяет Podbag запускать поды (экспериментально). Сброс и удаление стирают рабочие нагрузки и данные кластера. |
| `kube contexts`, `kube counts`, `kube list`, `kube inspect`, `kube migrate` | Запрашивать контексты и ресурсы через `kubectl`. Копировать отдельные Pods, Services, Deployments и PVC с файловой системой. Используйте `--context`, `--namespace` или `-A` с поддерживаемыми запросами, чтобы задать область. |
| `terraform init`, `terraform validate`, `terraform plan` | Запустить Terraform в текущем каталоге или в каталоге, заданном параметром `--project`. `--aws-version` (по умолчанию `5.0.0`) выбирает версию провайдера AWS из общего локального зеркала только для чтения. Используйте `--aws-version ''` для обычной установки провайдеров проекта. |
| `cri serve` | Предоставить сокет Unix CRI для kubelet от root в Linux. Задать путь к сокету, конфигурацию CNI и пути к её программам, драйвер cgroup или обработчики RuntimeClass. |
| `lab list`, `lab install`, `lab start`, `lab remove` | Синхронизировать список Обучения, установить локальный модуль, запустить изолированное упражнение или удалить модуль и его прогресс. Используйте `start --tui` для трека TUI поддерживаемого модуля. |
| `tutorial install`, `tutorial status`, `tutorial run`, `tutorial session`, `tutorial remove` | Установить, проверить, выполнить, автоматизировать или удалить упражнение с томом и HTTP. `run --input` читает JSON из файла или стандартного ввода. `session` читает одно действие JSON на строку. |
| `settings show`, `settings language`, `settings theme`, `settings sidebar` | Посмотреть предпочтения панели или изменить язык, тему или боковую панель TUI. |
| `settings startup status`, `settings startup enable`, `settings startup disable` | Посмотреть или настроить запуск Desktop при входе в систему. |
| `settings registry list`, `settings registry show`, `settings registry host` | Вывести список готовых реестров и учётных записей или задать хост настраиваемого реестра из списка. |
| `tui` | Открыть панель в терминале. При необходимости используйте `--engine`, `--settings` или `--no-mouse`. |

[Локальный кластер](/docs/reference/#local-development-cluster) · [Kubernetes](/docs/reference/#kubernetes) · [Terraform](/docs/reference/#terraform-projects) · [Сочетания клавиш TUI](/docs/tui/#keys)

## Диагностика, хранилище, обновления и ВМ {#system}

| Команда | Действие |
|---|---|
| `info` | Показать версию движка, число контейнеров по состояниям, число образов, хранилище и системные ресурсы. `info --json` выводит отчёт, совместимый с Docker. |
| `check`, `check-image` | Проверить требования к хосту или проверить программы в образе на совместимость с CPU и библиотекой C. В Linux используйте `check --apparmor-profile`, чтобы вывести профиль. |
| `completions` | Вывести правила дополнения по Tab для оболочки, например `bash`, `zsh`, `fish` или `powershell`. |
| `system df`, `system prune`, `system verify` | Показать использование диска, удалить неиспользуемые образы или проверить хеши сохранённых файлов. `verify --fix` удаляет неиспользуемые образы, которые используют повреждённые файлы. После этого загрузите их снова через pull или load. |
| `system compression`, `system compress`, `system decompress` | Узнать или изменить режим автоматического сжатия, сжать неиспользуемые образы или распаковать их до следующего запуска. Время простоя задаётся параметром `compression --after`. |
| `system config show`, `system config check`, `system config apply` | Вывести `config.toml` в виде JSON, проверить конфигурацию из стандартного ввода или сохранить проверенное изменение. |
| `system registry-proxy`, `system network-settings` | Посмотреть или изменить прокси реестров, мост по умолчанию или встроенный DNS. |
| `upgrade` | Обновить CLI и Podbag Desktop, если он установлен, из одного и того же выпуска. Загружаются только те части, которым нужно обновление. Используйте `--check`, чтобы узнать, есть ли новая версия, и добавьте `--json` для скриптов. Используйте `--version`, чтобы выбрать версию. |
| `vm start`, `vm stop`, `vm restart`, `vm status` | Управлять средой Linux в macOS и Windows. Используйте `status --json` для машиночитаемого вывода. В Windows дистрибутив WSL Podbag переходит в спящий режим после 60 секунд простоя, а следующая команда движка запускает его. |
| `vm logs`, `vm resources`, `vm set` (macOS) | Читать журналы консоли или смотреть и настраивать CPU, память, выключение при простое и общие пути. |
| `vm sync list`, `vm sync add`, `vm sync now`, `vm sync remove` (macOS) | Вывести список, добавить, синхронизировать или удалить синхронизируемые папки. |
| `vm storage`, `vm storage grow`, `vm storage move` (macOS) | Посмотреть, увеличить или переместить диск ВМ. |
| `vm rm` (Windows) | Удалить дистрибутив WSL Podbag и его данные. |

[Хранение и сжатие образов](/docs/reference/#images) · [ВМ в macOS](/docs/reference/#macos) · [Windows WSL](/docs/reference/#windows-experimental) · [Обновления](/docs/reference/#update-podbag)

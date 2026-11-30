---
title: "Обучение Podbag · Запустите два сервиса с Docker Compose"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, compose, desktop, docker, networks, training]
summary: "Опишите два контейнера в compose.yaml, запустите их одной командой, а остановите и удалите другой."
outline: "Ход обучения"
draft: false
---

Docker Compose запускает несколько контейнеров из одного файла, `compose.yaml`. В файле указано, какие образы запускать, какие порты публиковать и как контейнеры находят друг друга. В этом модуле Compose запускает в podbag сервер с именем `api` и веб-сервер с именем `web`.

**Время** 10–15 минут.

![docker compose читает compose.yaml и запускает api и web в сети lab_default; web обращается к api по имени и публикует 127.0.0.1:18107](architecture-ru-light.svg)

## Запустите модуль

Вам нужны Podbag Desktop и CLI версии 0.4.0 или новее. Также нужны Docker CLI и плагин Docker Compose (`docker compose`). Docker Engine не нужен. Шаги с Docker CLI работают в Linux и macOS. В Windows Podbag Desktop не показывает этот модуль.

Откройте **Training** в Podbag Desktop и выберите **Запустите два сервиса с Docker Compose**. Новые модули появляются после нажатия **Обновить**. Или выполните эту команду в терминале:

```sh
podbag lab start docker-compose
```

Продолжайте в приглашении `training $`.

Чтобы выполнять шаги в TUI, а не в Podbag Desktop, добавьте `--tui`.

```sh
podbag lab start docker-compose --tui
```

В TUI нажмите `:`, чтобы открыть оболочку Training для шага с командой. Введите `exit`, чтобы вернуться в TUI. Нажмите `q`, чтобы завершить сессию.

В этой оболочке `docker` обращается к движку учебной сессии. Сессия кладёт `compose.yaml` в учебный каталог:

```yaml
name: lab
services:
  api:
    image: docker.io/library/busybox:1.37.0
    container_name: api
    command: ["sh", "-c", "mkdir -p /www && echo 'Hello from api' > /www/index.html && exec httpd -f -p 8080 -h /www"]
  web:
    image: docker.io/library/busybox:1.37.0
    container_name: web
    depends_on: [api]
    ports:
      - "127.0.0.1:18107:8080"
    command: ["sh", "-c", "mkdir -p /www && until wget -qO /www/index.html http://api:8080/; do sleep 1; done && exec httpd -f -p 8080 -h /www"]
```

- `name: lab` — это имя проекта. Compose добавляет его в имена того, что создаёт, например сети `lab_default`.
- `container_name` оставляет имена контейнеров короткими: `api` и `web`.
- `api` отдаёт `Hello from api` и не публикует порт.
- `web` получает страницу от `api` и отдаёт её копию на `127.0.0.1:18107`. Он повторяет попытку каждую секунду, пока `api` не ответит.

Если при запуске сессии порт `18107` занят, Training записывает в файл другой порт и показывает его в своих командах.

## Загрузите образ

Учебная сессия начинается с пустого хранилища образов. Оба сервиса в `compose.yaml` используют `docker.io/library/busybox:1.37.0`, поэтому сначала загрузите этот образ.

```sh
docker pull docker.io/library/busybox:1.37.0
```

- **В Podbag Desktop:** выберите **Учебные контейнеры → Загрузить docker.io/library/busybox:1.37.0**.
- **В TUI:** откройте **Образы**, нажмите `p`, введите `docker.io/library/busybox:1.37.0` и нажмите `Enter`.

Podbag проверяет, что образ сохранён.

## Выведите список сервисов

```sh
docker compose config --services
```

Compose читает `compose.yaml` и выводит имя каждого сервиса. Пока ничего не запущено. Podbag ищет строку `web`.

## Запустите сервисы

```sh
docker compose up -d
```

Compose создаёт сеть `lab_default`, а затем запускает в ней `api` и `web`. `depends_on` запускает `api` первым. `-d` возвращает вас в приглашение, а контейнеры продолжают работать. Podbag проверяет, что `web` работает, публикует порт и показывает **Hello from api**.

## Выведите список работающих сервисов

```sh
docker compose ps
```

Список показывает только контейнеры этого проекта, с их состоянием и портами. Podbag ищет в выводе `127.0.0.1:18107->8080/tcp`.

## Обратитесь к api по имени

Выполните команду в работающем контейнере `web`.

```sh
docker compose exec web wget -qO- http://api:8080/
```

Compose поместил оба контейнера в `lab_default`. podbag сообщает каждому контейнеру в сети имена остальных, поэтому `api` ведёт к серверу. Podbag проверяет, что вывод — `Hello from api`.

## Откройте страницу в Desktop

Перейдите в **Учебные контейнеры → web → Показать порты**. Выберите **Открыть в браузере**. Страница показывает **Hello from api**. Podbag проверяет ответ HTTP 200 и этот текст.

- **В Podbag Desktop:** выберите **Учебные контейнеры → web → Показать порты**.
- **В TUI:** выберите `web` в списке **Контейнеры** и нажмите `Enter`.
- **В Podbag Desktop:** выберите **Открыть в браузере**.
- **В TUI:** откройте `http://127.0.0.1:18107/` в браузере. Когда страница появится, нажмите `o`.

## Очистите и завершите

```sh
docker compose down
exit
```

`down` останавливает и удаляет оба контейнера и сеть `lab_default`. Podbag проверяет, что контейнеров не осталось. Затем `exit` удаляет временную учебную сессию. Training показывает модуль как завершённый.

---
title: "Обучение Podbag · Используйте Docker CLI с Podbag"
date: 2026-11-26
author: team
categories: [how-to]
tags: [cli, containers, desktop, docker, training]
summary: "Направьте команду docker на Podbag, запустите с её помощью веб-сервер и посмотрите на тот же контейнер в podbag и в Desktop."
outline: "Ход обучения"
draft: false
---

podbag может предоставлять API Docker Engine. Команда `docker` работает с этим API, поэтому с podbag она работает так же, как с Docker. В этом модуле вы запустите веб-сервер командой `docker` и увидите его в podbag и в Desktop.

**Время** 10 минут.

![Команда docker обращается к API Docker, который предоставляет podbag; она запускает контейнер web, который публикует 127.0.0.1:18106](architecture-ru-light.svg)

## Запустите модуль

Вам нужны Podbag Desktop и CLI версии 0.4.0 или новее. Также нужен Docker CLI (команда `docker`). Docker Engine не нужен. Шаги с Docker CLI работают в Linux и macOS. В Windows Podbag Desktop не показывает этот модуль.

Откройте **Training** в Podbag Desktop и выберите **Используйте Docker CLI с Podbag**. Новые модули появляются после нажатия **Обновить**. Или выполните эту команду в терминале:

```sh
podbag lab start docker-cli
```

Продолжайте в приглашении `training $`. В этой оболочке `docker` обращается к учебной сессии. Сессия предоставляет API Docker на своём сокете и направляет на него `DOCKER_HOST`. Другие ваши настройки docker не меняются.

Чтобы выполнять шаги в TUI, а не в Podbag Desktop, добавьте `--tui`.

```sh
podbag lab start docker-cli --tui
```

В TUI нажмите `:`, чтобы открыть оболочку Training для шага с командой. Введите `exit`, чтобы вернуться в TUI. Нажмите `q`, чтобы завершить сессию.

## Узнайте версию движка

```sh
docker version
```

Вывод состоит из двух частей. `Client` — это команда docker. `Server` — это движок, с которым она работает. Здесь сервер — `podbag`. Podbag ищет в выводе `Server: podbag`.

## Загрузите образ командой docker

```sh
docker pull docker.io/library/busybox:1.37.0
```

- **В Podbag Desktop:** выберите **Учебные контейнеры → Загрузить docker.io/library/busybox:1.37.0**.
- **В TUI:** откройте **Образы**, нажмите `p`, введите `docker.io/library/busybox:1.37.0` и нажмите `Enter`.

Команда docker просит podbag загрузить образ. podbag скачивает его и хранит в своём хранилище. Podbag проверяет, что образ `busybox:1.37.0` существует.

## Запустите веб-сервер командой docker

Если порт по умолчанию `18106` уже занят, используйте порт, который показывает Training.

```sh
docker run -d --name web -p 127.0.0.1:18106:8080 docker.io/library/busybox:1.37.0 sh -c 'mkdir -p /www && echo "Hello from the Docker CLI" > /www/index.html && exec httpd -f -p 8080 -h /www'
```

Опции те же, что и у `podbag run`. Podbag проверяет, что `web` работает, публикует порт и показывает **Hello from the Docker CLI**.

## Выведите список контейнеров командой docker

```sh
docker ps
```

Список показывает `web` и его порт, `127.0.0.1:18106->8080/tcp`. Podbag ищет в выводе `web`.

## Выведите те же контейнеры командой podbag

```sh
podbag ps
```

podbag показывает тот же контейнер. Движок один, а `docker` и `podbag` — два способа с ним работать. Podbag ищет в выводе `web`.

## Откройте страницу в Desktop

Перейдите в **Учебные контейнеры → web → Показать порты**. Выберите **Открыть в браузере**. Страница показывает **Hello from the Docker CLI**. Podbag проверяет ответ HTTP 200 и этот текст.

- **В Podbag Desktop:** выберите **Учебные контейнеры → web → Показать порты**.
- **В TUI:** выберите `web` в списке **Контейнеры** и нажмите `Enter`.
- **В Podbag Desktop:** выберите **Открыть в браузере**.
- **В TUI:** откройте `http://127.0.0.1:18106/` в браузере. Когда страница появится, нажмите `o`.

## Очистите и завершите

Остановите и удалите контейнер командой `docker`. Podbag проверяет, что `web` остановлен, а затем что его больше нет.

- **В Podbag Desktop:** выберите **Учебные контейнеры → web → Остановить**. Кнопка «Остановить» — это значок □ у правого края строки `web`.
- **В TUI:** выберите `web` в списке **Контейнеры** и нажмите `x`.
- **В Podbag Desktop:** выберите **Учебные контейнеры → web → Удалить** и подтвердите.
- **В TUI:** выберите `web` в списке **Контейнеры**, нажмите `d`, затем `y`.

```sh
docker stop web
docker rm web
exit
```

Временная учебная сессия удаляется. Training показывает модуль как завершённый.

Вне Training команда `podbag system docker use` направляет команду docker на podbag, а `podbag system docker restore` возвращает прежнюю настройку. См. раздел «Docker API» в руководстве по использованию podbag.

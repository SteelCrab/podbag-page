---
title: "Обучение Podbag · Сохраните файлы при смене контейнеров"
date: 2026-11-21
author: team
categories: [how-to]
tags: [cli, containers, desktop, training]
summary: "Том хранит файлы, которые остаются после удаления контейнера."
image: read-en.png
image_alt: "Сохраните файлы при смене контейнеров"
outline: "Ход обучения"
draft: false
---

Том хранит файлы, которые остаются после удаления контейнера. Посмотрите анимацию, а затем повторите те же действия с `app-a` и `app-b`.

**Время** 15 минут

![app-a записывает note.txt в том training-data, а app-b читает его; том остаётся после удаления обоих контейнеров](architecture-ru-light.svg)

## Курс для начинающих

[Запустите первый контейнер](../container-basics/) → [Откройте веб-сервер в браузере](../web-basics/) → **Сохраните файлы при смене контейнеров** → [Замените и очистите веб-сервис](../web-service-lifecycle/)

[![Том остаётся после замены контейнера](volume-life.webp)](volume-life.mp4)

## Начните учебную сессию

Нужны Podbag Desktop и CLI версии 0.4.0 или новее.

Откройте **Training** в Podbag Desktop и выберите **Сохраните файлы при смене контейнеров**. Новые модули появляются после **Обновить**. Выполните в терминале команду запуска, которую показывает модуль.

```sh
podbag lab start volume-persistence
```

Продолжайте, когда появится приглашение `training $`. У учебной сессии своё хранилище образов, и сначала оно пустое.

![Начните учебную сессию](start-en.png)

Чтобы выполнять шаги в TUI вместо Podbag Desktop, добавьте `--tui`.

```sh
podbag lab start volume-persistence --tui
```

В TUI нажмите `:`, чтобы открыть учебную оболочку для шага с командой. Введите `exit`, чтобы вернуться в TUI. Нажмите `q`, чтобы завершить сессию.

## Загрузите образ

Учебная сессия начинается с пустого хранилища образов. Контейнеры в этом модуле запускаются из `docker.io/library/busybox:1.37.0`, поэтому сначала загрузите его.

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **В Podbag Desktop:** Выберите **Учебные контейнеры → Загрузить docker.io/library/busybox:1.37.0**.
- **В TUI:** Откройте **Образы**, нажмите `p`, введите `docker.io/library/busybox:1.37.0` и нажмите `Enter`.

Podbag проверяет, что образ сохранён.

![Кнопка «Загрузить docker.io/library/busybox:1.37.0» в «Учебных контейнерах»](gui-pull-en.png)

## Создайте том

Создайте в учебной сессии именованный том `training-data`.

```sh
podbag volume create training-data
```

- **В Podbag Desktop:** Выберите **Учебные тома → Создать том training-data**.
- **В TUI:** Откройте **Тома**, нажмите `v`, введите `training-data` и нажмите `Enter`.

![Создайте том](create-en.png)

## Запишите файл из app-a

`-v training-data:/data` подключает том к контейнеру. Команда записывает `note.txt`, и `app-a` завершается.

```sh
podbag run --name app-a --network none -v training-data:/data docker.io/library/busybox:1.37.0 sh -c 'printf "%s\n" "hello from app-a" > /data/note.txt'
```

![Запишите файл из app-a](write-en.png)

## Удалите app-a

Удалите остановленный контейнер. Том остаётся в учебной сессии.

```sh
podbag rm app-a
```

- **В Podbag Desktop:** Выберите **Учебные контейнеры → app-a → Удалить** и подтвердите.
- **В TUI:** Выберите `app-a` в разделе **Контейнеры**, нажмите `d`, затем `y`.

![Удалите app-a](removeWriter-en.png)

## Прочитайте файл из app-b

`app-b` подключает тот же том. Суффикс `:ro` делает его доступным только для чтения. Терминал показывает `hello from app-a`.

```sh
podbag run --name app-b --network none -v training-data:/data:ro docker.io/library/busybox:1.37.0 cat /data/note.txt
```

![Прочитайте файл из app-b](read-en.png)

![Прочитайте файл из app-b](terminal-read-en.png)

## Удалите app-b

Удалите второй контейнер, чтобы освободить том перед его удалением.

```sh
podbag rm app-b
```

- **В Podbag Desktop:** Выберите **Учебные контейнеры → app-b → Удалить** и подтвердите.
- **В TUI:** Выберите `app-b` в разделе **Контейнеры**, нажмите `d`, затем `y`.

![Удалите app-b](removeReader-en.png)

## Откройте сведения о томе

`volume inspect` показывает сведения о томе, например его имя и точку монтирования. Выполните команду или откройте том в Desktop или в TUI.

```sh
podbag volume inspect training-data
```

- **В Podbag Desktop:** Выберите **Учебные тома → training-data**.
- **В TUI:** Выберите `training-data` в разделе **Тома** и нажмите `Enter`.

Podbag проверяет, что в сведениях указано `training-data`.

![Откройте сведения о томе](inspect-en.png)

![Откройте сведения о томе](gui-inspect-en.png)

## Удалите том

`volume rm` удаляет том и файлы в нём. Выполните команду или удалите том в Desktop или в TUI. В Desktop убедитесь, что диалоговое окно называет `training-data`.

```sh
podbag volume rm training-data
```

- **В Podbag Desktop:** Выберите **Учебные тома → training-data → Удалить** и подтвердите.
- **В TUI:** Выберите `training-data` в разделе **Тома**, нажмите `d`, затем `y`.

Podbag проверяет, что `training-data` больше нет.

![Удалите том](delete-en.png)

![Удалите том](gui-delete-en.png)

## Проверьте список томов

Вернитесь в тот же терминал. В списке томов больше нет `training-data`.

```sh
podbag volume ls
```

![Проверьте список томов](checkVolumes-en.png)

## Завершите учебную сессию

Выполните команду, которую показывает последний шаг. Training записывает выполнение после удаления учебной среды.

```sh
exit
```

![Завершите учебную сессию](finish-en.png)

![Training показывает, что все шаги выполнены](complete-en.png)

[Следующий модуль · Замените и очистите веб-сервис](../web-service-lifecycle/)

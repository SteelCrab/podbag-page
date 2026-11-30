---
title: "Обучение Podbag · Настройте hosts и DNS для контейнера"
date: 2026-11-27
author: team
categories: [how-to]
tags: [cli, networking, dns, training]
summary: "Добавьте имя хоста с --add-host, задайте DNS-сервер, домен поиска и параметры с --dns, --dns-search и --dns-option и прочитайте /etc/hosts и /etc/resolv.conf."
outline: "Ход обучения"
draft: false
---

Контейнер находит другие компьютеры по имени с помощью двух файлов. `/etc/hosts` — это постоянный список имён и адресов. `/etc/resolv.conf` указывает, у какого DNS-сервера спрашивать остальные имена. DNS — это система, которая превращает имена в адреса. `podbag run` может записать оба файла за вас. В этом модуле вы задаёте их и читаете.

**Время** 10 минут.

![podbag run --add-host записывает db.training в /etc/hosts контейнера; --dns, --dns-search и --dns-option записывают строки nameserver, search и options файла /etc/resolv.conf в dns-demo](architecture-ru-light.svg)

## Запустите модуль

Откройте **Training** в Podbag Desktop и выберите **Настройте hosts и DNS для контейнера**. Новые модули появляются после нажатия **Обновить**. Или выполните эту команду в терминале:

```sh
podbag lab start hosts-and-dns
```

Нужен Podbag 0.4.0 или новее. Продолжайте в приглашении `training $`.

Чтобы выполнять шаги в TUI, а не в Podbag Desktop, добавьте `--tui`.

```sh
podbag lab start hosts-and-dns --tui
```

В TUI нажмите `:`, чтобы открыть учебную оболочку для шага с командой. Введите `exit`, чтобы вернуться в TUI. Нажмите `q`, чтобы завершить сессию.

## Загрузите образ busybox

```sh
podbag pull docker.io/library/busybox:1.37.0
```

- **В Podbag Desktop:** Выберите **Учебные контейнеры → Загрузить docker.io/library/busybox:1.37.0**.
- **В TUI:** Откройте **Образы**, нажмите `p`, введите `docker.io/library/busybox:1.37.0` и нажмите `Enter`.

Podbag проверяет, что образ есть.

## Добавьте имя хоста

`--add-host NAME:IP` добавляет строку в `/etc/hosts` контейнера. Тогда контейнер находит `NAME` по адресу `IP` без DNS. Это удобно для тестового сервера, у которого нет имени в DNS.

```sh
podbag run --rm --add-host db.training:192.0.2.10 docker.io/library/busybox:1.37.0 cat /etc/hosts
```

Контейнер выводит свой `/etc/hosts`. В одной строке есть `192.0.2.10` и `db.training`. Адрес `192.0.2.10` предназначен только для примеров. Podbag проверяет наличие `db.training`.

`--add-host` можно указать несколько раз. Адрес `host-gateway` обозначает ваш компьютер, но в некоторых конфигурациях его нет. Пример — движок без root, который работает без прав root.

## Запустите контейнер с настройками DNS

Три параметра меняют `/etc/resolv.conf`:

- `--dns` задаёт DNS-сервер.
- `--dns-search` задаёт домен поиска. Тогда короткое имя, например `db`, проверяется и как `db.training.example`.
- `--dns-option` добавляет параметр. `ndots:2` означает: для имени, в котором меньше 2 точек, сначала проверяется домен поиска.

```sh
podbag run -d --name dns-demo --dns 192.0.2.53 --dns-search training.example --dns-option ndots:2 docker.io/library/busybox:1.37.0 sleep 3600
```

Контейнер продолжает работать, поэтому вы можете заглянуть внутрь. Podbag проверяет, что `dns-demo` работает.

## Найдите DNS-сервер

```sh
podbag exec dns-demo grep nameserver /etc/resolv.conf
```

Вывод — `nameserver 192.0.2.53`. Podbag проверяет эту строку. В файле также могут быть строки комментариев с вашего компьютера.

## Найдите домен поиска

```sh
podbag exec dns-demo grep search /etc/resolv.conf
```

Podbag проверяет строку `search training.example`.

## Найдите параметр DNS

```sh
podbag exec dns-demo grep options /etc/resolv.conf
```

Podbag проверяет строку `options ndots:2`.

## Наведите порядок и завершите модуль

Удалите контейнер. Он всё ещё работает, поэтому `-f` сначала останавливает его.

- **В Podbag Desktop:** Выберите **Учебные контейнеры → dns-demo → Удалить** и подтвердите.
- **В TUI:** Выберите `dns-demo` в **Контейнеры**, нажмите `d`, затем `y`.

```sh
podbag rm -f dns-demo
exit
```

`podbag create` принимает те же параметры. В Compose то же делают `extra_hosts` и `dns`. Временная учебная сессия удаляется. Training показывает модуль как завершённый.

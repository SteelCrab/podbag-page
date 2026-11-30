---
title: "Podbag 0.2.0"
date: 2026-11-21
author: team
categories: [announcements]
tags: [release, kubernetes, migration, registries, desktop]
summary: "Загружайте образы из реестров, собирайте из Dockerfile, запускайте поды Kubernetes в Linux и копируйте данные между движками и кластерами."
image: card-ru.png
image_alt: "Podbag 0.2.0"
draft: false
---

Вышел Podbag 0.2.0. В этом выпуске появились сборка образов и публикация в реестры. Также можно копировать существующие образы и данные в другой движок или кластер Kubernetes.

## Сборка и загрузка образов

Соберите образ из Dockerfile с помощью `podbag build`. Загружайте образы из реестра или отправляйте туда собранные образы.

```dockerfile
FROM mirror.gcr.io/library/alpine:3.22
CMD ["echo", "Hello from Podbag"]
```

Сохраните файл в пустой папке и выполните там эти команды. [Скачать Dockerfile](Dockerfile)

```sh
podbag build -t hello .
podbag run --rm hello
```

Контейнер выводит `Hello from Podbag`.

В Podbag Desktop откройте **Загрузить образ** и выберите Docker Hub, GitHub Container Registry или свой адрес реестра. Введите имя образа и тег. Для приватных образов используйте вход Docker, у которого есть доступ к реестру.

![Выбор реестра показывает Docker Hub, GitHub и Amazon ECR](registry-en.png "Выберите реестр в Podbag Desktop.")

## Копирование между движками и кластерами

Используйте `podbag migrate` или меню «Миграция» в Desktop, чтобы копировать одноплатформенные образы, остановленные контейнеры и локальные тома между движками, совместимыми с Docker. Источник остаётся на месте.

![Диалог миграции выбирает Docker как источник и Podbag как назначение для pgdata](engine-copy-en.png "Скопируйте том pgdata из Docker в Podbag.")

Desktop копирует отдельные Pod, Service, Deployment и файловые persistent volume claim (PVC) между контекстами Kubernetes. Привязанный файловый PVC переносит свои файлы и проверяет их в месте назначения. Перед копированием остановите нагрузки, которые пишут в исходный том. [Требования к миграции](https://github.com/SteelCrab/podbag/blob/v0.2.0/docs/usage.md#migrate-between-engines-or-kubernetes-clusters)

![Диалог завершения проверяет файлы, скопированные из qa-a в qa-b](cluster-copy.png "Проверьте копию тома между кластерами Kubernetes.")

## Kubernetes, Swarm и Desktop

На узле Linux запустите `podbag cri serve` как среду выполнения контейнеров для Kubernetes. Опубликованный тест k3s сравнивает Docker Engine и Podbag на одном и том же узле. [Тест нагрузки k3s](/blog/k3s-30-pods-docker-podbag/)

![Под web работает на worker-1, один контейнер готов](kubernetes-pods-en.png "Проверьте готовность пода в Podbag Desktop.")

Podbag также запускает сервисы и стеки Docker Swarm на одном узле.

![Команды Docker CLI инициализируют Swarm, создают три реплики web и выводят список задач](swarm-example.png "Пример с Docker CLI, подключённым к Podbag.")

Используйте `podbag tui` или Desktop, чтобы управлять контейнерами и образами и переключать контекст Docker CLI. На Apple silicon Desktop настраивает число CPU, память и время простоя до выключения для ВМ Linux.

![Настройки виртуальной машины показывают элементы управления CPU, памятью и выключением при простое](vm-settings.png "Задайте ограничения ВМ Linux для macOS в Desktop.")

## Установка 0.2.0

В Linux или macOS на Apple silicon установите CLI 0.2.0 следующими командами. Установщик проверяет контрольную сумму SHA-256 загрузки.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.2.0 sh
podbag --version
```

Desktop доступен в виде пакетов DEB или RPM для Linux AMD64 и ARM64 и в виде ZIP для Mac на Apple silicon. В macOS установите CLI до первого запуска Desktop. Экспериментальному CLI для Windows нужен WSL 2. CLI для Android ARM64 поддерживает команды для образов. [Загрузки 0.2.0](https://github.com/SteelCrab/podbag/releases/tag/v0.2.0)

Чтобы применить исправления меток времени файлов и crontab к затронутому образу, сохранённому версией 0.1.0, удалите образ и загрузите его снова (pull или load). [Полный список изменений](https://github.com/SteelCrab/podbag/blob/v0.2.0/CHANGELOG.md#v020-2026-11-20)

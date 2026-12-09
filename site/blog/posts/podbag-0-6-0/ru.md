---
title: "Podbag 0.6.0"
date: 2026-12-09
author: team
categories: [announcements]
tags: [release, git, sandboxes, terraform, desktop, tui]
summary: "Создавайте песочницу для каждой ветки Git, запускайте Terraform с общими файлами AWS-провайдера и переводите простаивающие движки Windows и Linux в спящий режим."
image: card-ru.png
image_alt: "Podbag 0.6.0"
draft: false
---

Когда несколько агентов программирования изменяют одно рабочее дерево Git, их изменения могут конфликтовать. В Podbag 0.6.0 появились песочницы на основе снимков Git, операции Terraform и спящий режим движка в Windows и Linux.

## Снимки Git для рабочих пространств отдельных веток {#git-sandboxes}

Песочницу можно создать из локальной ветки или коммита. Отслеживаемые файлы с одинаковым содержимым и режимом Git совместно используют хранилище между снимками. Каждое рабочее пространство хранит собственные изменения.

В Desktop откройте **Песочницы Git**, выберите **Новая песочница**, репозиторий и ветку или коммит. В TUI нажмите `W`. Настройки MCP выбранного рабочего пространства можно скопировать для подключения агента программирования.

![Песочницы Git в Podbag Desktop с выбранной веткой](/images/git-sandboxes/desktop.png "Предпросмотр разработки с демонстрационными данными рабочих пространств.")

В репозитории Git создайте рабочее пространство из HEAD, измените файл и экспортируйте изменения в виде Git-патча.

```sh
podbag sandbox create --name agent-a --image python:3.13-alpine --repo . --ref HEAD
podbag sandbox exec agent-a -- sh -c 'echo sandbox > /workspace/sandbox-note.txt'
podbag sandbox stop agent-a
podbag sandbox patch agent-a > agent-a.patch
git apply --check agent-a.patch
```

Проверяйте и применяйте патч на исходном базовом коммите. Сохраните доступ к репозиторию для экспорта патча. Снимок включает отслеживаемые файлы выбранного коммита. Для незакоммиченных изменений или подмодулей можно использовать песочницу каталога с `--workspace`.

В опубликованном тесте сборки в разработке на Linux ARM64 с десятью ветками по 300 MiB снимки заняли дополнительно {{n:442.20}} MiB на диске. Результаты измерений хранилища, памяти и времени создания приведены в [тесте десяти веток](/blog/git-sandbox-worktree-benchmark/).

## Terraform с общим зеркалом AWS {#terraform}

Podbag запускает Terraform 1.10.0 внутри своего движка. Проекты, выбирающие одну версию AWS-провайдера, могут повторно использовать проверенные файлы общего локального зеркала. В интерфейсе Terraform показаны общий размер файлов проектов и выделенное дисковое пространство зеркала.

![Команды Terraform и использование диска зеркалом в Podbag Desktop](terraform-mirror.png "Предпросмотр разработки с демонстрационными данными зеркала.")

Выполните команды в каталоге проекта Terraform или откройте **Terraform** в Desktop. В TUI Podbag нажмите `T`.

```sh
podbag terraform init --aws-version 5.0.0
podbag terraform validate
podbag terraform plan
```

[Читайте результаты теста зеркал провайдеров Terraform](/blog/terraform-aws-provider-mirrors/).

## Спящий режим и Windows TUI {#platforms}

- Движок Windows на основе WSL и запускаемая по запросу служба Linux переходят в спящий режим при простое и пробуждаются при следующей команде контейнера. Активные рабочие нагрузки поддерживают работу движка.
- В Windows Console Host интерфейс TUI использует совместимые символы для значков, границ и обозначений клавиш.

## Обновление и загрузка {#downloads}

Два выпуска после версии 0.5.0 также улучшили обновления.

- Начиная с 0.5.1, `podbag upgrade` проверяет версии CLI и установленного Desktop вместе и устанавливает доступные обновления.
- В 0.5.2 появилась [поддержка NixOS flake](https://github.com/SteelCrab/podbag/blob/v0.6.0/docs/usage.md#nixos) для x86-64 и ARM64. Desktop показывает элементы обновления при наличии более новой версии.

Выполните следующие команды, чтобы обновить установленный Podbag и проверить его версию.

```sh
podbag upgrade
podbag --version
```

Загрузки CLI для Linux имеют отдельные имена файлов. Сборки с glibc компилируются на Debian 12. Сборки с musl статически скомпонованы.

| Сборка Linux | x86-64 | ARM64 |
| --- | --- | --- |
| glibc | [podbag-x86_64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-glibc) | [podbag-aarch64-linux-glibc](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-glibc) |
| Статическая musl | [podbag-x86_64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-x86_64-linux-musl) | [podbag-aarch64-linux-musl](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/podbag-aarch64-linux-musl) |

Проверяйте обе сборки с помощью [SHA256SUMS](https://github.com/SteelCrab/podbag/releases/download/v0.6.0/SHA256SUMS). CLI доступен и на [crates.io](https://crates.io/crates/podbag/0.6.0) по команде `cargo install podbag --version 0.6.0 --locked`.

[Скачать Podbag 0.6.0](https://github.com/SteelCrab/podbag/releases/tag/v0.6.0) · [Полный список изменений](https://github.com/SteelCrab/podbag/blob/v0.6.0/CHANGELOG.md#v060-2026-12-09)

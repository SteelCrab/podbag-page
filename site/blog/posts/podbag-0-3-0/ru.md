---
title: "Podbag 0.3.0"
date: 2026-11-21
author: team
categories: [announcements]
tags: [release, desktop, windows, training, tui]
summary: "Установите Podbag Desktop в Windows, запустите встроенную ВМ Linux на Apple silicon и изучите работу с контейнерами в четырёх упражнениях с подсказками."
image: card-ru.png
image_alt: "Podbag 0.3.0"
draft: false
---

Вышел Podbag 0.3.0. В нём есть нативные установщики для Windows, пакет Desktop для macOS со встроенным движком и четыре учебных модуля для начинающих.

## Установите Podbag Desktop

- **Windows x86_64 и ARM64.** Скачайте MSI для вашего процессора. Откройте **Podbag Desktop** из меню «Пуск». Включите WSL 2, чтобы запускать контейнеры.
- **macOS на Apple silicon.** Распакуйте ZIP-архив Desktop и откройте `podbag.app`. Desktop запускает ВМ Linux со встроенным движком.
- **Linux x86_64 и ARM64.** Установите пакет DEB или RPM для вашего дистрибутива и процессора. Пакет содержит движок.

[Скачать Podbag 0.3.0](https://github.com/SteelCrab/podbag/releases/tag/v0.3.0)

## Учитесь с помощью Обучения Podbag

Откройте **Training** в Desktop. Четыре модуля охватывают запуск контейнера, публикацию локальной веб-страницы, хранение файлов в томе и замену веб-сервиса. Следуйте каждому руководству, чтобы установить его модуль. Desktop отслеживает ваш прогресс и выполняет упражнения в изолированных учебных сессиях. [Начните с первого контейнера](/ru/blog/container-basics/)

![Podbag Desktop показывает учебные модули для начинающих и текущую команду](https://podbag.dev/blog/web-basics/start-en.png)

## Работайте из терминала

Используйте `podbag tui`, чтобы создавать тома, входить в реестры, импортировать образы или просматривать ресурсы Kubernetes. В CLI появились `podbag engine`, `podbag import`, `podbag kube`, `podbag settings` и `podbag tutorial`.

Установите CLI в Linux или в macOS на Apple silicon. Установщик проверяет загруженный файл по контрольной сумме SHA-256.

```sh
curl -fsSL https://podbag.dev/install.sh | PODBAG_VERSION=v0.3.0 sh
podbag --version
```

[Полный список изменений](https://github.com/SteelCrab/podbag/blob/v0.3.0/CHANGELOG.md#v030-2026-11-21)

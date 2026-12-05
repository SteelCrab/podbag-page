---
title: "Podbag TUI · Kubernetes y ajustes"
date: 2026-11-27
author: team
categories: [how-to]
tags: [tui, kubernetes, settings]
summary: "Instala un clúster local de Kubernetes, mira los pods, servicios, despliegues y solicitudes de volumen de un clúster, inicia módulos de formación y cambia el motor, la VM, el idioma y el tema en Ajustes."
image: tui-settings-es.png
image_alt: "El menú Ajustes de podbag tui"
outline: "En esta guía"
draft: false
---

La TUI instala un clúster local de Kubernetes y muestra los recursos de un clúster. Su página **Ajustes** cambia cómo funcionan podbag y la TUI.

**Tiempo** 5 minutos.

## Instala un clúster local

1. Pulsa `F6` y elige **Instalar Kubernetes local**.
2. En macOS, elige dónde se ejecuta el clúster: **Máquina virtual de Podbag** o **Motor Docker local separado**.
3. Elige el **Entorno de ejecución de pods**: **containerd** o **Podbag (experimental)**.
4. Escribe la versión de Kubernetes o déjala vacía para usar el valor predeterminado de kind.
5. Escribe el número de nodos, de 1 a 255.
6. Revisa el resumen y elige **Crear clúster**.

La TUI muestra el progreso. La tarea sigue en marcha cuando sales de esta pantalla. Cuando el clúster está listo, `F6` muestra **Administrar el clúster local**: mira sus detalles, restablécelo o elimínalo.

## Mira un clúster de Kubernetes

La TUI usa `kubectl` y sus contextos. Instala `kubectl` primero.

1. Pulsa `F6` y elige **Recursos de Kubernetes**.
2. Elige el contexto del clúster: **Contexto actual** o un contexto por su nombre.
3. Elige el espacio de nombres: el del contexto o **Todos los espacios de nombres**.
4. Elige el tipo de recurso. Cada tipo muestra su número de elementos.

![Los recursos de Kubernetes en podbag tui con su número de elementos](tui-kubernetes-es.png)

La lista muestra cada recurso como `namespace/nombre`. Pulsa `Enter` para verlo en JSON. **Actualizar** vuelve a leer la lista. La TUI solo lee el clúster. No lo cambia.

En un clúster de OpenShift, **Routes** es también un tipo de recurso. La TUI lo muestra solo cuando la API del clúster ofrece Routes. Un Route muestra su host y su ruta, su Servicio y su modo de TLS, por ejemplo `default/shop   shop.example.com/cart  frontend  edge`.

## Inicia un módulo de formación

Pulsa `F8`. **Tutoriales** muestra los módulos de [Formación](/es/training/). Escribe para buscarlos.

- Elige un módulo y luego **Iniciar práctica · TUI** o **Iniciar práctica · CLI** para practicarlo.
- **Abrir la guía web** abre la guía del módulo en tu navegador.

También puedes instalar un archivo de lección y ejecutar sus ejercicios en un entorno de práctica.

1. Descarga un archivo de lección, por ejemplo `volume-api.podbag` de [Práctica · Leer por HTTP el JSON de un volumen](../volume-api-lab/).
2. Elige **Elegir archivo** y escribe la ruta del archivo.
3. Elige **Instalar módulo**.
4. Elige **Iniciar práctica**.

**Eliminar módulo** elimina la lección.

## Modelos, extensiones y constructores

- `F10` **Modelos** ejecuta un modelo local de Ollama: descarga un modelo y luego genera texto.
- `F11` **Extensiones** instala, activa o desactiva y elimina extensiones.
- `F12` **Constructores** gestiona los constructores de Buildx del motor.

## Cambia los ajustes

Pulsa `F9` o inicia la TUI con `podbag tui --settings`. Escribe una palabra para buscar un ajuste.

![El menú Ajustes de podbag tui](tui-settings-es.png)

- **Motor:** conéctate a otro motor o mira la versión del motor.
- **Máquina virtual:** con podbag en macOS y Windows. Mira la VM, iníciala, detenla o reiníciala. En macOS, **Aplicar** cambia las CPU, la memoria y el tiempo de inactividad. Pregunta si el cambio se aplica ahora o en el próximo inicio. `V` también inicia o detiene la VM.
- **Actualizaciones:** mira la versión, busca una actualización y actualiza podbag.
- **Idioma:** el idioma del sistema o uno de ocho idiomas.
- **Tema:** los colores del sistema, claro u oscuro.
- **Abrir Podbag Desktop al iniciar sesión:** actívalo o desactívalo.
- **Terminal:** abre tu shell. Escribe `exit` para volver a la TUI.
- **Notificaciones:** muestra o borra los resultados de las tareas y elige si se muestran los mensajes habituales.
- **Comando de terminal**, **Bandeja del sistema** y **Abrir una nueva ventana de terminal:** gestiona el comando `podbag`, inicia la bandeja o abre tu shell en una ventana nueva.
- **Acerca de** y **Abrir GitHub.**
- **Constructores**, **Clúster local**, **Configuración del motor**, **Red**, **Comprimir imágenes sin uso** y **Proxies del registro:** el motor de podbag y sus herramientas.
- **Almacenamiento de la VM**, **Carpetas compartidas** y **Carpetas sincronizadas:** el disco y las carpetas de la VM de macOS.

En macOS, la VM se apaga cuando está inactiva. La TUI muestra entonces **Modo de reposo**. El siguiente comando de contenedor vuelve a iniciar la VM.

La TUI guarda el idioma, el tema y la barra lateral en `terminal.json`. La carpeta es `~/.podbag` en macOS, `~/.config/podbag` en Linux y `%LOCALAPPDATA%\podbag` en Windows.

## Usa los menús

Estas páginas son menús. `↑` `↓` eligen, al escribir se filtra el menú, `Enter` abre y `Esc` vuelve atrás. Con el ratón, haz doble clic en una fila, o haz clic en ella y luego en **Enter**.

## Más

La [guía de uso de podbag](https://github.com/SteelCrab/podbag/blob/main/docs/usage.md) tiene todas las teclas y opciones de la TUI. Vuelve a [cómo usar la TUI](/es/training/tui/).

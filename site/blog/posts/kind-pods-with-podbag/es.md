---
title: "Kind sin containerd: 30 pods en 444 MiB con Podbag"
date: 2026-12-02
author: steelcrab
categories: [engineering, benchmarks]
tags: [kind, kubernetes, k3s, cri, containerd]
summary: "Dejamos que Podbag ejecutara los pods de un clúster Kind en lugar del containerd del nodo. Un nodo con 30 pods ocupó 444 MiB en lugar de 749 MiB. Después ejecutamos las pruebas de conformidad de Kubernetes, 1.000 pods y 8 horas de fallos."
image: card-es.png
image_alt: "Kind sin containerd: 30 pods en 444 MiB con Podbag"
draft: false
---

Un nodo de Kind es un contenedor. Dentro de él, containerd ejecuta los pods. Podbag tiene su propio servidor CRI, `podbag cri serve`. CRI es la interfaz que usa el kubelet para iniciar pods. Así que nos hicimos una pregunta: ¿qué pasa cuando Podbag ejecuta los pods de un nodo de Kind?

Primero medimos la memoria. Después comprobamos si el resultado es fiable. La opción ya es un ajuste experimental en la rama main de podbag, y llega con la próxima versión.

## Qué cambia en el nodo

- **Con containerd**: el kubelet llama a containerd. Cada pod recibe un proceso shim y un proceso pause, y después su aplicación.
- **Con Podbag**: el kubelet llama a `podbag cri serve`. Cada pod recibe solo su aplicación. Un pequeño proceso vigila todos los contenedores del nodo.

Así, cada pod añade 3 procesos a un nodo con containerd, y 1 proceso con Podbag.

## Memoria en un clúster Kind

VM Linux en un portátil · Ubuntu 26.04 · ARM64 · 4 CPU · 3.8 GiB · kind v0.33.0 · `kindest/node` v1.35.8 · podbag 0.4.1 · pods: `busybox:1.36` que ejecutan `sleep`

Podbag ejecutó los nodos de Kind en las dos columnas. Solo cambió el runtime dentro de los nodos. Creamos un clúster y añadimos pods de 10 en 10. Cada valor es la memoria que el sistema ocupa para el clúster, como mediana de 3 rondas.

| Clúster | containerd en los nodos | Podbag en los nodos |
|---|---:|---:|
| 1 nodo, sin pods | {{n:492.8}} MiB | {{n:386.8}} MiB |
| 1 nodo, 30 pods | {{n:748.7}} MiB | {{n:444.2}} MiB |
| 3 nodos, sin pods | {{n:711.4}} MiB | {{n:526.9}} MiB |
| 3 nodos, 30 pods | {{n:970.8}} MiB | {{n:584.6}} MiB |
| Cada pod añadido | {{n:8.5}} MiB | {{n:1.9}} MiB |
| Cada nodo de trabajo añadido | {{n:109}} MiB | {{n:70}} MiB |

Con 30 pods en un nodo, el clúster ocupó {{n:304.5}} MiB menos. La mayor parte viene de los pods: un pod costó {{n:1.9}} MiB en lugar de {{n:8.5}} MiB.

## ¿Es fiable?

Un número pequeño no basta. Un runtime debe ser correcto, y debe seguir siéndolo durante horas. Por eso creamos en AWS dos clústeres k3s de cuatro nodos cada uno. Uno ejecutaba sus pods con el containerd de k3s. El otro los ejecutaba con `podbag cri serve`. Las máquinas y la versión de k3s eran las mismas.

8 × m7i-flex.large · x86_64 · 2 vCPU · 8 GiB · Ubuntu 26.04.1 LTS · Linux 7.0.0-1018-aws · k3s v1.37.2+k3s1 · containerd 2.3.7-k3s1 · Podbag: compilaciones de la rama main del 2026-12-01, todas en [18aeb37](https://github.com/SteelCrab/podbag/commit/18aeb37cfd7baf673e0ffea88fff52e0ffa0dcbf)

### Conformidad y aplicaciones reales

- **Conformidad de Kubernetes**: Podbag pasó 461 de 462 pruebas. La única prueba que falló comprueba el servidor de API, y también falló en el clúster con containerd.
- **Validación CRI** (critest v1.37.0): pasaron 117 pruebas y no falló ninguna.
- **Aplicaciones reales**: pasaron 13 de 13 comprobaciones. Cubren un despliegue web, Redis, PostgreSQL con un volumen cuyos datos sobreviven al reinicio de un pod, ConfigMap, Secret, DNS de Service, un Job de 20 pods, logs, un CronJob y port-forward. En una actualización gradual con carga fallaron 0 de 532 solicitudes.

### 300 pods, y después {{n:1000}} pods

Iniciamos 300 pods en los cuatro nodos y los eliminamos. Después, un Job ejecutó {{n:1000}} pods cortos, 25 a la vez. En la tabla, "Runtime" significa los procesos del runtime de contenedores en un nodo. PSS es la memoria que ocupa un proceso, con las páginas compartidas contadas una sola vez.

| Medición | containerd | Podbag |
|---|---:|---:|
| 300 pods listos | {{n:21}} s | {{n:15}} s |
| 300 pods eliminados | {{n:15}} s | {{n:14}} s |
| {{n:1000}} pods cortos terminados | {{n:138}} s | {{n:105}} s |
| Procesos del runtime por nodo, 0 → 75 pods | 3–9 → 153–159 | 2 → 2 |
| Memoria del runtime por nodo (PSS), 0 → 75 pods | 135–149 → 575–596 MiB | {{n:6.8}}–{{n:9.7}} → {{n:6.8}}–{{n:9.7}} MiB |
| Archivos abiertos del runtime por nodo, 0 → 75 pods | 61–181 → {{n:3012}}–{{n:3126}} | 22–37 → 402–407 |

Los {{n:1000}} pods terminaron con éxito en los dos clústeres. Después de la prueba, Podbag no dejó nada atrás: los cgroups, los montajes, los espacios de nombres de red y los archivos abiertos estaban como antes.

### Ocho horas con fallos

Durante 8 horas, cada clúster atendió solicitudes HTTP a través de un Service y escribió filas en PostgreSQL. Cada 5 minutos, un script provocó un fallo en un nodo, 93 en total: un proceso del servidor web terminado a la fuerza (23), el runtime terminado a la fuerza (16), el kubelet reiniciado (16), los procesos que vigilan los contenedores terminados a la fuerza (16), el nodo aislado del servidor durante 30 segundos (15) y el nodo reiniciado (7).

| Medición | containerd | Podbag |
|---|---:|---:|
| Solicitudes enviadas | {{n:133440}} | {{n:132857}} |
| Solicitudes que fallaron | {{n:0.27}}% | {{n:0.26}}% |
| Escrituras en la base de datos que fallaron | 27 de {{n:2831}} | 19 de {{n:2832}} |
| Memoria del runtime por nodo (PSS) | 132–193 MiB | {{n:7}}–{{n:9.5}} MiB |
| Archivos abiertos del runtime por nodo | 60–181 | 27–32 |

Al final, los cuatro nodos estaban listos y todos los pods estaban en ejecución. Cada escritura en la base de datos que recibió respuesta estaba en la tabla. La memoria y los archivos abiertos de Podbag no crecieron en 8 horas.

## Cómo usarlo

La opción es experimental, y containerd sigue siendo el valor por defecto.

```sh
podbag kube create --runtime podbag
kubectl get nodes -o wide      # CONTAINER-RUNTIME muestra podbag://
```

- En Podbag Desktop y en la TUI, elige **Podbag (experimental)** en **Entorno de ejecución de pods** al crear el clúster local.
- Necesita la VM de Podbag en macOS, o un motor de Podbag con root en Linux.
- Los nodos usan la imagen de nodo estándar de Kind. Podbag monta cuatro archivos pequeños en cada nodo, así que no se construye ninguna imagen de nodo.
- Un restablecimiento conserva la opción.

[El cambio en GitHub](https://github.com/SteelCrab/podbag/pull/252) · [Kind](https://kind.sigs.k8s.io/) · [k3s](https://k3s.io/) · [critest](https://github.com/kubernetes-sigs/cri-tools) · [Conformidad de Kubernetes](https://github.com/cncf/k8s-conformance)

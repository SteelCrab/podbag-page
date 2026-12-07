---
title: "Tres mirrors de Terraform con una sola copia del proveedor de AWS"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [aws, terraform, storage]
summary: "Tres proyectos desplegaron Fargate en Seúl y Tokio. Los enlaces entre réplicas del proveedor ahorraron 657.11 MiB de disco. Repetimos la prueba con Docker."
image: architecture.png
image_alt: "VPC de Seúl y Tokio dentro de AWS y ejecutor de Terraform con el volumen del proveedor fuera de la nube."
draft: false
---

PODBAG gestiona las imágenes de contenedor archivo por archivo. Si varias imágenes contienen archivos idénticos, su almacén puede conservar una sola copia. Nos preguntamos si podíamos aprovechar esa idea al ejecutar Terraform.

Aunque un proyecto despliegue en Seúl y otro en Tokio, ambos pueden usar el mismo binario del proveedor de AWS si coinciden la plataforma de ejecución y la versión del proveedor. ¿Qué pasaría si cada proyecto conservara la ruta de su mirror y ambas rutas apuntaran al mismo archivo? Esperábamos ahorrar disco y que el sistema operativo reutilizara las páginas que ya tenía en RAM. En tres proyectos medimos por separado el espacio en disco, las páginas residentes del archivo y la memoria de los procesos de Terraform.

## Medición con un servicio privado en Fargate {#fargate}

Cada raíz tiene una VPC en dos zonas. El ALB público acepta la dirección /32 del cliente. Dos tareas privadas descargan la misma imagen de ECR en su región. ECR y Logs usan puntos de conexión de interfaz. Las capas pasan por el punto de conexión de puerta de enlace de S3.

![Medición con un servicio privado en Fargate](fargate.svg)

| Método | Disco · MiB | Caché · MiB | RSS del plan o consulta · MiB | HTTP listo · s | Borrado · s |
| --- | ---: | ---: | ---: | ---: | ---: |
| AWS CLI | — | — | {{n:87.59}} | {{n:54.79}} | {{n:240.04}} |
| Terraform CLI | {{n:1166.39}} | {{n:100.75}} | {{n:440.98}} | {{n:54.98}} | {{n:233.56}} |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:446.57}} | {{n:54.96}} | {{n:243.59}} |
| PODBAG | {{n:985.76}} | {{n:985.69}} | {{n:442.62}} | {{n:60.80}} | {{n:233.49}} |
| PODBAG + links | {{n:328.65}} | {{n:328.56}} | {{n:463.48}} | {{n:60.41}} | {{n:234.04}} |

Disco y caché suman tres réplicas. Las demás columnas muestran la mediana de un ciclo por raíz. AWS CLI consulta ECS directamente. Terraform usa el estado existente de la base. macOS conserva su caché.

Los enlaces físicos ahorraron {{n:657.11}} MiB ({{n:66.66}}%) de disco y {{n:657.12}} MiB de páginas residentes frente a PODBAG con copias. Con tres inicios sin red, el mismo diseño en Docker ocupó {{n:328.64}} MiB de disco y {{n:328.56}} MiB de caché.

Los 15 despliegues pasaron la comprobación HTTP 200 del ALB y la prueba de contenido dentro de cada tarea con dos destinos sanos y dos tareas con el resumen de imagen esperado. Cada tarea reservó 512 MiB. El proceso de la aplicación ocupó {{n:0.39}}–{{n:0.43}} MiB de RSS.

La red y el ALB permanecieron entre ciclos. La auditoría tras el borrado encontró cero recursos del ensayo en las categorías revisadas de ambas regiones. En la auditoría quedaban 6 revisiones retiradas de la definición de tarea en DELETE_IN_PROGRESS.

[Infraestructura](https://github.com/SteelCrab/podbag/blob/46fc4dd0aa3e7fb6efc0bc930eb78ca03c0e9d4a/dev/bench/terraform-fargate/README.md) · [Observaciones](https://github.com/SteelCrab/podbag/blob/46fc4dd0aa3e7fb6efc0bc930eb78ca03c0e9d4a/dev/bench/terraform-fargate/measurements.json) · [AWS ECR](https://docs.aws.amazon.com/AmazonECR/latest/userguide/vpc-endpoints.html) · [ECS](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/delete-task-definition-v2.html)

## Prueba inicial con una VPC y un grupo de seguridad

Desarrollo en Seúl, producción en Seúl y producción en Tokio tienen raíces independientes. Cada raíz crea una VPC y un grupo de seguridad de aplicación sin reglas de entrada ni de salida. Fuera de AWS se usa una imagen oficial de Terraform. El publicador verifica el paquete con el archivo de bloqueo, calcula el hash de cada archivo y crea enlaces físicos en los mirrors. Los proyectos montan el volumen en modo de solo lectura.

![VPC de Seúl y Tokio dentro de AWS y ejecutor de Terraform con el volumen del proveedor fuera de la nube.](architecture.svg)

## Disco, caché de archivos y memoria de procesos

En un Apple M5, Docker y PODBAG usaron máquinas virtuales Linux ARM64 con 5 vCPU y 6 GiB cada una. Usamos Terraform 1.10.0 y el proveedor AWS 5.0.0. Tras desalojar de la caché solo los archivos de prueba, inicializamos las tres raíces y contamos las páginas residentes por inodo. Con copias la caché pasó de 328.56 a 657.12 y a 985.69 MiB. Con enlaces se mantuvo en 328.56 MiB.

| Mirrors en Linux | Disco · MiB | Caché · MiB | RSS máximo de plan · MiB |
| --- | ---: | ---: | ---: |
| Docker | {{n:985.77}} | {{n:985.69}} | {{n:401.11}} |
| PODBAG | {{n:985.77}} | {{n:985.69}} | {{n:434.85}} |
| PODBAG · hard links | {{n:328.64}} | {{n:328.56}} | {{n:432.81}} |

El RSS es la mediana de los picos observados en los tres árboles de procesos. El RSS y la caché se pueden solapar. El plan con enlaces aún usó unos 433 MiB. Un mirror compartido también guarda una sola copia si no hacen falta rutas independientes. Un volumen Docker puede usar enlaces físicos en un sistema de archivos compatible.

En macOS, los tres mirrors de Terraform ocuparon 1.166,39 MiB y la mediana del RSS máximo de plan fue de 399,97 MiB. Las páginas ya estaban en memoria después de copiar los archivos. AWS CLI no usa el proveedor de Terraform. Su instalación ocupó 199,64 MiB. Tras las consultas de VPC quedaron 31,94 MiB residentes y la mediana del RSS máximo de las consultas fue de 127,48 MiB.

## Creación y eliminación en AWS

Cada método creó y eliminó una VPC y un grupo de seguridad por raíz. La tabla suma tres ejecuciones, una por raíz. Terraform incluye init, plan, apply y destroy. AWS CLI mide los comandos directos de creación y eliminación. Las descargas y consultas de verificación quedan fuera.

| Método | Creación · s | Eliminación · s | Total · s |
| --- | ---: | ---: | ---: |
| AWS CLI | {{n:10.23}} | {{n:5.73}} | {{n:15.96}} |
| Terraform CLI | {{n:13.46}} | {{n:13.94}} | {{n:39.24}} |
| Docker | {{n:13.20}} | {{n:13.34}} | {{n:32.20}} |
| PODBAG | {{n:12.75}} | {{n:12.62}} | {{n:29.76}} |
| PODBAG · hard links | {{n:14.05}} | {{n:13.65}} | {{n:32.41}} |

Se eliminaron las 15 VPC y los 15 grupos de seguridad de aplicación. Tampoco quedaron tablas de rutas, ACL de red, grupos de seguridad ni interfaces de red asociados a esas VPC en las dos regiones.

## Ejecutar el ejemplo

Empiece con la prueba sin conexión. El ejemplo para equipos usa claves de estado independientes en S3, bloqueo nativo, cifrado KMS, comprobación de cuenta y credenciales de rol temporales. Los tiempos medidos corresponden al estado local y excluyen el backend S3.

```sh
cd dev/bench/terraform-aws
export TF_MIRROR_VOLUME=tf-aws-example
./prepare.sh "$TF_MIRROR_VOLUME"
podbag run --rm --network none -v "$PWD:/lab:ro" -v "$TF_MIRROR_VOLUME:/store:ro" \
  --entrypoint /bin/sh docker.io/hashicorp/terraform:1.10.0 /lab/tests/offline.sh
```

[Ejemplo e instrucciones](https://github.com/SteelCrab/podbag/tree/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws) · [Datos originales](https://github.com/SteelCrab/podbag/blob/224a143299256bd42378c750e1054140868bcdb3/dev/bench/terraform-aws/measurements.json) · [Guía de seguridad de AWS](https://docs.aws.amazon.com/prescriptive-guidance/latest/terraform-aws-provider-best-practices/security.html) · [Iconos de arquitectura de AWS](https://aws.amazon.com/architecture/icons/)

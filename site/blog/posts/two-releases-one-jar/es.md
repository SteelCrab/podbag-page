---
title: "Dos versiones y un mismo JAR. ¿Cuántas copias quedan en disco?"
date: 2026-12-08
author: team
categories: [engineering, benchmarks]
tags: [Spring PetClinic, Docker, Podman, Podbag]
summary: "Desplegamos dos versiones de ocho servicios de Spring PetClinic. En 1 minuto y 42 segundos, el vídeo muestra cómo guardan Docker, Podman y Podbag una misma biblioteca de Java."
image: /images/petclinic-intro-es.jpg
image_alt: "Reproducir la comparación de Spring PetClinic con audio en inglés y subtítulos en español"
---

El servicio de clientes y el de visitas leen `spring-core-6.2.1.jar`. Al reconstruir las imágenes para la segunda versión, cambiaron las capas. El contenido de la biblioteca seguía siendo idéntico. ¿Cuántas copias quedaron en disco?

[![Reproducir la comparación de Spring PetClinic con audio en inglés y subtítulos en español](/images/petclinic-intro-es.jpg)](/media/petclinic-intro-es.mp4)

## Por qué cambia el uso de disco

En esta prueba con Linux, guardar las dos versiones ocupó 2970 MiB con Docker, 1783 MiB con Podman y 903 MiB con Podbag usando composefs. Podbag guardó una sola copia de los archivos idénticos presentes en capas distintas. Cuando ambos servicios leyeron la misma parte del JAR, Linux también pudo reutilizar la página que ya tenía en memoria.

En 0:43 se compara el uso de disco. En 0:58 se muestra la memoria de los procesos del motor con 100 contenedores en ejecución. A partir de 1:10 se sigue el recorrido de ambos servicios al leer el JAR.

[Consultar las condiciones y los resultados de la prueba](https://github.com/SteelCrab/podbag/blob/931804aa3e911cce12b0328d7c26d29c7f854f84/docs/benchmarks-msa.md#results)

La TUI se ejecuta en la terminal y admite el teclado y el ratón. Esta guía corresponde a Podbag 0.6.1.

## Abre la TUI y elige un motor {#open}

```sh
podbag tui
```

Usa una terminal de al menos 80×24. Mira el motor en la parte superior. Cuando están disponibles, también ves el estado de la VM y el destino de `docker`. Las listas se actualizan con los eventos del motor. Si el flujo de eventos no está disponible, se actualizan cada dos segundos. En una terminal ancha, el número de recursos y los detalles del objeto seleccionado aparecen junto a la lista.

- En el menú de acciones, abre **Ajustes → Motor → Conectar** para elegir Podbag, Docker, Podman, Kiri, un contexto de Docker o un socket. Desktop usa la misma elección guardada.
- Pulsa `E` para alternar entre Podbag y Docker. Ejecuta `podbag tui --engine docker` para usar Docker solo en esta sesión.
- Pulsa `D` para dirigir el comando `docker` a Podbag o restaurar el contexto anterior. Confirma el cambio cuando se te pida. Las terminales con `DOCKER_HOST` definido siguen usando esa dirección.

![Lista de imágenes de la TUI con las acciones, las etiquetas y el tamaño de la imagen seleccionada](/blog/tui-images/tui-images-es.png)

## Listas y atajos {#keys}

| Teclas | Acción |
|---|---|
| `1`, `2`, `3`, `4` | Abre Contenedores, Imágenes, Volúmenes o Redes. |
| `Tab`, `Shift+Tab`, `←`, `→` | Cambia de lista. |
| `Alt+←`, `Alt+→` | Vuelve a listas, detalles, registros, recursos de Kubernetes y módulos de Training. |
| `↑` o `k`, `↓` o `j` | Selecciona una fila. |
| `PgUp`, `PgDn`, `Home` o `g`, `End` o `G` | Mueve varias filas o salta al principio o al final. |
| `Enter` o `i` | Inspecciona el recurso seleccionado. |
| `/`, `Ctrl+F`, `Ctrl+K` | Busca en la lista. Pulsa `Esc` para borrar la búsqueda. |
| `F5` | Actualiza la lista. |
| `a` o `F2` | Abre las acciones. Escribe para filtrar y pulsa `Enter` para elegir. |
| `R` | Abre **Ejecutar contenedor**. |
| `F6`, `F7`, `F8`, `F9` | Abre Kubernetes, Migración, Tutoriales o Ajustes. |
| `F10`, `F11`, `F12` | Abre Modelos, Extensiones o Constructores. |
| `W`, `T` | Con el motor local de Podbag, abre Entornos aislados de Git o Terraform. |
| `V` | Inicia o detiene la VM local de Podbag. Pide confirmación antes de detenerla. |
| `N` | Muestra los últimos 50 resultados de tareas. |
| `b`, `[`, `]` | Muestra u oculta la barra lateral, o ajusta su ancho. |
| `m`, `?`, `q` | Activa o desactiva el ratón, abre la ayuda o sale de la TUI. |

## Ejecuta y gestiona contenedores {#actions}

Pulsa `R` para abrir **Ejecutar contenedor**. En Imágenes, el formulario empieza con la imagen seleccionada. Define el nombre, los puertos, las variables de entorno, los volúmenes, el comando, la política de reinicio y la eliminación al detenerse. Si falta la imagen, primero se descarga. El contenedor nuevo se abre en sus registros.

| Vista | Teclas y acciones |
|---|---|
| Contenedores | `s` inicia, `x` detiene, `r` reinicia y `l` abre registros en directo. `e` abre un shell en esta terminal y `t` lo abre en una ventana de terminal nueva. |
| Contenedores | En motores compatibles, `p` pausa o reanuda y `n` cambia el nombre. |
| Imágenes | `p` abre la descarga de imágenes. `R` ejecuta la imagen seleccionada. `I` muestra sus etiquetas, archivos y capas. `S` la analiza con Trivy. Con Podbag, `M` importa imágenes de Docker. |
| Volúmenes | Pulsa `v` para crear un volumen con nombre. |
| Listas de recursos | Pulsa `d` o `Delete` para eliminar la selección. Pulsa `c` para limpiar recursos sin uso de la lista actual. Revisa la confirmación. |
| Detalles y registros | Usa las flechas y las teclas de página para desplazarte. En registros, `f` activa o desactiva el seguimiento y `w` ajusta las líneas largas. En diálogos compatibles, `y` copia. `Esc` vuelve a la lista. |

Las acciones dependen del motor y de las CLI instaladas.

## Descarga o importa imágenes {#pull}

1. Pulsa `p` en Imágenes. Usa `Tab` o `Shift+Tab` para cambiar de registro, o `F2` para buscar un servicio o servidor.
2. Pulsa `F3` para iniciar sesión en un registro privado. ECR, GAR y ACR requieren el servidor completo y el comando indicado. Para un registro propio, introduce el servidor.
3. Introduce el nombre o la referencia completa de la imagen. Si tu motor permite buscar en Docker Hub, elige el resultado con las flechas y selecciona una etiqueta. Pulsa `Enter` para descargar.
4. Para copiar desde Docker local, elige Podbag y pulsa `M` en Imágenes. Marca etiquetas con `Space` y revisa con `Enter`.

## Kubernetes, migraciones, sandboxes y Training {#tools}

- Pulsa `F6` para abrir Kubernetes. Elige **Instalar Kubernetes local** o **Administrar el clúster local** para crear, restablecer o quitar el clúster Kind local. Elige la versión de Kubernetes, el número de nodos y el entorno de ejecución de pods. La tarea sigue en marcha si sales de la pantalla de progreso.
- Elige **Recursos de Kubernetes** para consultar un clúster. Instala `kubectl` en el equipo. Elige un contexto y un espacio de nombres. Consulta Pods, Services, Deployments y PVC. En OpenShift, abre o inspecciona las Routes. Puedes filtrar e inspeccionar el JSON.
- Pulsa `F7` para abrir la migración. Elige motor o clúster de origen, recurso y destino. Revisa el plan y, cuando termine la copia, la verificación del destino.
- Pulsa `W` para abrir **Entornos aislados de Git** con el motor local de Podbag. Elige una rama del repositorio actual para crear un sandbox con un nombre sugerido, o usa **Opciones** para indicar un nombre o una imagen de ejecución. Selecciona un espacio de trabajo para abrir un shell en `/workspace`, guardar un parche de Git o mostrar el **Comando del servidor MCP** para un agente de programación. [Detalles de los sandboxes de Git](/docs/reference/#sandboxes-from-git-commits)
- Pulsa `T` o elige **Acciones → Terraform** con el motor local de Podbag. Introduce el directorio del proyecto y la versión del proveedor AWS, y después ejecuta `init`, `validate` o `plan`. Borra la versión para usar la instalación normal de proveedores del proyecto. [Detalles de Terraform](/docs/reference/#terraform-projects)
- Pulsa `F8` para abrir tutoriales. Consulta y busca los módulos de Training. Después abre una guía o inicia su práctica en la CLI o la TUI. También puedes instalar un ejercicio local `.podbag`.
- Usa `podbag lab start <module> --tui` para abrir un ejercicio web en la TUI. Pulsa `:` para abrir el shell de práctica o `o` cuando el paso pida abrir una página web. [Prácticas con la TUI](/training/tui/)
- Pulsa `F10` para Modelos con un motor local de Ollama, `F11` para Extensiones y `F12` para los constructores de Buildx.

## Ajustes y ratón {#settings}

Pulsa `F9` o inicia con `podbag tui --settings`. Escribe el nombre de un ajuste para encontrarlo. Cambia el motor, el idioma, el tema y el inicio de sesión. Puedes buscar actualizaciones, gestionar el comando de terminal `podbag`, iniciar el icono de la bandeja del sistema o abrir una ventana de terminal nueva. En macOS y Windows, puedes inspeccionar, iniciar, detener o reiniciar la VM. En macOS también puedes ajustar CPU, memoria, inactividad, disco y carpetas compartidas. Reinicia ahora o aplica al próximo arranque.

Haz clic en pestañas, filas y botones del panel para seleccionarlos. Haz doble clic para ver detalles. En un menú con búsqueda, haz clic en una fila y después en **Enter**. Usa la rueda para desplazar listas y registros. También puedes pulsar los atajos de la parte inferior y los botones de confirmación. Para seleccionar texto de la terminal, desactiva el ratón con `m` o inicia con `podbag tui --no-mouse`.

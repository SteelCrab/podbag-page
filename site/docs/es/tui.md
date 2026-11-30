La TUI se ejecuta en la terminal y admite el teclado y el ratón. Esta guía corresponde a Podbag 0.4.0.

## Abre la TUI y elige un motor {#open}

```sh
podbag tui
```

Usa una terminal de al menos 80×24. Mira el motor en la parte superior. Cuando están disponibles, también ves el estado de la VM y el destino de `docker`. Las listas se actualizan con los eventos del motor. Si el flujo de eventos no está disponible, se actualizan cada dos segundos.

- En el menú de acciones, abre **Ajustes → Motor → Conectar** para elegir Podbag, Docker, Podman, Kiri, un contexto de Docker o un socket. Desktop usa la misma elección guardada.
- Pulsa `E` para alternar entre Podbag y Docker. Ejecuta `podbag tui --engine docker` para usar Docker solo en esta sesión.
- Pulsa `D` para dirigir el comando `docker` a Podbag o restaurar el contexto anterior. Confirma el cambio cuando se te pida. Las terminales con `DOCKER_HOST` definido siguen usando esa dirección.

![Lista de volúmenes de la TUI con atajos debajo de los recursos](/blog/tui-volumes-networks/tui-volumes-es.png)

## Listas y atajos {#keys}

| Teclas | Acción |
|---|---|
| `1`, `2`, `3`, `4` | Abre Contenedores, Imágenes, Volúmenes o Redes. |
| `Tab`, `Shift+Tab`, `←`, `→` | Cambia de lista. |
| `Alt+←`, `Alt+→` | Recorre el historial de listas. |
| `↑` o `k`, `↓` o `j` | Selecciona una fila. |
| `PgUp`, `PgDn`, `Home` o `g`, `End` o `G` | Mueve varias filas o salta al principio o al final. |
| `Enter` o `i` | Inspecciona el recurso seleccionado. |
| `/`, `Ctrl+F`, `Ctrl+K` | Busca en la lista. Pulsa `Esc` para borrar la búsqueda. |
| `F5` | Actualiza la lista. |
| `a` o `F2` | Abre las acciones. Escribe para filtrar y pulsa `Enter` para elegir. |
| `F6`, `F7`, `F8`, `F9` | Abre Kubernetes, Migración, Tutoriales o Ajustes. |
| `b`, `[`, `]` | Muestra u oculta la barra lateral, o ajusta su ancho. |
| `m`, `?`, `q` | Activa o desactiva el ratón, abre la ayuda o sale de la TUI. |

## Gestiona contenedores y recursos {#actions}

| Vista | Teclas y acciones |
|---|---|
| Contenedores | `s` inicia, `x` detiene, `r` reinicia, `l` abre registros en directo y `e` abre un shell. |
| Contenedores | En motores compatibles, `p` pausa o reanuda y `n` cambia el nombre. |
| Imágenes | Pulsa `p` para abrir la descarga de imágenes. |
| Volúmenes | Pulsa `v` para crear un volumen con nombre. |
| Listas de recursos | Pulsa `d` o `Delete` para eliminar la selección. Pulsa `c` para limpiar recursos sin uso de la lista actual. Revisa la confirmación. |
| Detalles y registros | Usa las flechas y las teclas de página para desplazarte. En registros, `f` activa o desactiva el seguimiento. En diálogos compatibles, `y` copia. `Esc` vuelve a la lista. |

Para crear un contenedor mientras usas la TUI, ejecuta `podbag run` en otra terminal o elige **Ejecutar un contenedor** en Desktop. Las acciones dependen del motor y de las CLI instaladas.

## Descarga o importa imágenes {#pull}

1. Pulsa `p` en Imágenes. Usa `Tab` o `Shift+Tab` para cambiar de registro, o `F2` para buscar un servicio o servidor.
2. Pulsa `F3` para iniciar sesión en un registro privado. ECR, GAR y ACR requieren el servidor completo y el comando indicado. Para un registro propio, introduce el servidor.
3. Introduce el nombre o la referencia completa de la imagen. Si tu motor permite buscar en Docker Hub, elige el resultado con las flechas y selecciona una etiqueta. Pulsa `Enter` para descargar.
4. Para copiar desde Docker local, elige Podbag y abre **Importar de Docker** en el menú de acciones. Marca etiquetas con `Space` y revisa con `Enter`.

## Kubernetes, migraciones y Training {#tools}

- Pulsa `F6` para abrir Kubernetes. Instala `kubectl` en el equipo. Elige un contexto y un espacio de nombres. Consulta Pods, Services, Deployments y PVC. En OpenShift aparecen Routes. Puedes filtrar e inspeccionar el JSON.
- Pulsa `F7` para abrir la migración. Elige motor o clúster de origen, recurso y destino. Revisa el plan y, cuando termine la copia, la verificación del destino.
- Pulsa `F8` para abrir tutoriales. Instala un ejercicio local `.podbag`, crea un volumen de práctica, edita el JSON, guarda con `Ctrl+S` y comprueba la respuesta HTTP. También puedes eliminar el ejercicio.
- Usa `podbag lab start <module> --tui` para abrir un ejercicio web en la TUI. Pulsa `:` para abrir el shell de práctica o `o` cuando el paso pida abrir una página web. [Prácticas con la TUI](/training/tui/)

## Ajustes y ratón {#settings}

Pulsa `F9` para cambiar el motor, el idioma, el tema y el inicio de sesión. Puedes buscar actualizaciones o abrir un shell local o la página del proyecto. En macOS y Windows, puedes inspeccionar, iniciar, detener o reiniciar la VM. En macOS también puedes ajustar CPU, memoria e inactividad. Reinicia ahora o aplica al próximo arranque.

Haz clic en pestañas y filas para seleccionarlas. Haz doble clic para ver detalles. Usa la rueda para desplazar listas y registros. También puedes pulsar los atajos de la parte inferior y los botones de confirmación. Para seleccionar texto de la terminal, desactiva el ratón con `m` o inicia con `podbag tui --no-mouse`.

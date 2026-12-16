Podbag Desktop permite gestionar contenedores, imágenes, volúmenes, redes, entornos aislados de Git, proyectos de Terraform y Kubernetes. Esta guía corresponde a Podbag 0.6.1.

![Lista de contenedores, motor y barra lateral de Podbag Desktop](/home/desktop-es-light.png)

## Ventana y motor {#workspace}

- Abre páginas desde la barra lateral. Cada lista tiene un campo de búsqueda y un botón para actualizar. Usa los botones Atrás y Adelante de la barra superior para recorrer el historial. Pulsa `Command+K` en macOS o `Ctrl+K` en Linux y Windows para ir a la búsqueda.
- Arrastra el borde de la barra lateral para ajustar su ancho. Haz doble clic en el borde para restablecerlo. Usa el botón de la barra superior, `Control+Command+S` en macOS o `Ctrl+B` en Linux y Windows para plegar o desplegar la barra.
- En **Ajustes → Motor**, elige Podbag, Docker, Podman, Kiri, un contexto de Docker o un socket. La TUI usa el mismo motor guardado. Las acciones disponibles dependen de ese motor.
- Abre la ventana desde la bandeja o la barra de menús de macOS. Allí ves el estado del motor y cuántos contenedores están en ejecución. En macOS también puedes iniciar o detener la VM. Cuando cierras la ventana, la aplicación deja de consultar el motor. Elige Salir para cerrarla por completo. La barra de estado muestra la versión del motor, las novedades y el comando de terminal. Abre Ajustes con `Command+,` o `Ctrl+,`.
- En macOS, la VM se apaga cuando está inactiva. La barra lateral, la bandeja y la barra de estado muestran entonces **Modo de reposo**. El siguiente comando de contenedor vuelve a iniciar la VM. También puedes elegir **Iniciar la VM**.

## Ejecuta y gestiona contenedores {#containers}

1. Abre **Contenedores → Ejecutar un contenedor**. También puedes pulsar **Ejecutar** en una imagen.
2. Introduce una referencia como `nginx:alpine`. Añade un nombre y puertos TCP o UDP si hacen falta. Deja vacío el puerto local para que el motor escoja uno.
3. En **Más opciones**, define variables de entorno, el comando, la política de reinicio o la eliminación al salir. Monta un volumen con nombre o una ruta absoluta del equipo en una ruta del contenedor. Marca solo lectura si procede.
4. Inicia el contenedor. Si falta la imagen, la aplicación la descarga y después abre los detalles y los registros.

Usa la lista para iniciar, detener, reiniciar o eliminar contenedores. En motores compatibles también puedes pausar, reanudar, cambiar el nombre y consultar el uso de recursos o los procesos. Abre los detalles para ver registros en directo, configuración y puertos publicados. Desde la vista de puertos puedes abrir la página web. **Abrir shell** ejecuta `sh` dentro del contenedor. Antes de borrar recursos en bloque, revisa el motor y la selección.

## Imágenes y registros de imágenes {#images}

- Abre **Imágenes → Descargar imagen**. Usa `Command+Shift+P` en macOS o `Ctrl+Shift+P` en Linux y Windows. Si el motor permite buscar en Docker Hub, elige un resultado y una etiqueta. También puedes introducir una referencia como `ghcr.io/owner/app:1` o elegir un registro predefinido.
- Pulsa **Iniciar sesión** e introduce un usuario y una contraseña o un token. En ECR, Google Artifact Registry y ACR, usa el comando de acceso indicado. Para un registro privado, indica servidor y puerto si hace falta.
- Con Podbag seleccionado, abre **Importar de Docker** para copiar imágenes con etiqueta desde Docker local.
- **Imágenes** muestra cada imagen una sola vez. Los nombres de repositorio y las etiquetas están en columnas separadas. La búsqueda encuentra nombres, etiquetas, ID de imagen y digests.
- Abre una imagen para ver sus detalles, tamaño y estado de compresión. Puedes ejecutarla o eliminarla. Configura la compresión automática en **Ajustes → Motor**.
- Con Podbag, abre una imagen y elige **Archivos**. Elige un archivo para ver su tamaño, las imágenes que lo comparten y la capa que lo añadió. Elige **Capas** para ver qué archivos añadió o modificó cada capa.
- Instala Trivy y abre **Seguridad → Analizar imagen** para consultar paquetes y vulnerabilidades. El primer análisis y las actualizaciones de la base de datos necesitan red. [Detalles del análisis](/docs/reference/#image-security-analysis)

## Volúmenes y redes {#storage}

- Abre **Volúmenes → Crear volumen** y asígnale un nombre. Desde la lista puedes inspeccionarlo o eliminarlo. Antes de borrarlo, comprueba qué contenedores lo usan.
- En **Redes**, consulta los nombres, los controladores y las conexiones. Puedes eliminar las redes sin uso.
- En **Ajustes → Red**, configura el puente predeterminado y el DNS integrado del motor Podbag. [Detalles de red](/docs/reference/#desktop-network-settings)

## Entornos aislados de Git y Terraform {#projects}

Selecciona el motor local de Podbag para usar estas páginas.

1. Abre **Entornos aislados de Git** y elige **Nuevo entorno**. Selecciona un repositorio local con **Examinar…** y elige una rama, o introduce un commit u otra referencia de Git. Usa **Opciones** para indicar el nombre del espacio de trabajo o la imagen de ejecución. Después, selecciona **Crear entorno**. En un repositorio sin commits, selecciona **Crear commit inicial y sandbox**.
2. Selecciona un espacio de trabajo para abrir su shell en `/workspace`, cambiarle el nombre o elegir **Guardar parche de Git** para exportar tus cambios. Los espacios de trabajo creados desde el mismo commit guardan una sola vez los archivos idénticos. Cada espacio de trabajo conserva sus propios cambios. **Guía rápida** vuelve a mostrar los pasos.
3. Para conectar un agente de programación, selecciona un espacio de trabajo y elige **Copiar configuración MCP**. Para que el agente cree espacios de trabajo en un repositorio, elige **Copiar configuración MCP del repositorio** en **Nuevo entorno**. Pega la entrada en la configuración de servidores MCP del agente y vuelve a cargarla. [Detalles de los sandboxes de Git](/docs/reference/#sandboxes-from-git-commits)

Abre **Terraform** para ejecutar `init`, `validate` o `plan` en un proyecto. Introduce la ruta absoluta de la carpeta del proyecto y una versión del proveedor AWS. Los proyectos con la misma versión comparten un espejo local de proveedores de solo lectura. Después de `init`, una tarjeta compara el total de archivos del proyecto con el uso de disco del espejo. Deja la versión vacía para usar la instalación normal de proveedores del proyecto. [Detalles de Terraform](/docs/reference/#terraform-projects)

## Kubernetes y migración {#kubernetes}

1. Instala `kubectl` en el equipo. Abre **Kubernetes** para ver **Clústeres**: el clúster local y los contextos de tu kubeconfig. **Estado** muestra **Conectado** o **Sin conexión**.
2. Elige un clúster y un espacio de nombres. Consulta Pods, Services, Deployments y PVC. Abre un recurso para ver su JSON. En OpenShift también aparecen las Routes. Elige **Kubernetes** en la barra lateral para volver a la lista de clústeres.
3. Elige **Añadir clúster** para abrir **Instalar Kubernetes local**. Los paquetes de Desktop incluyen Kind. En macOS, instala también la CLI de Docker. Elige el motor, la versión de Kubernetes y el número de nodos, y después **Crear clúster**. Puedes cerrar el diálogo mientras se crea el clúster. [Requisitos por plataforma](/docs/reference/#local-development-cluster)
4. Si ya hay un clúster local, el botón dice **Administrar el clúster local**. Restablecer o quitar el clúster elimina sus cargas y datos.

En **Entorno de ejecución de pods**, containerd es el valor por defecto. Con **Podbag (experimental)**, Podbag ejecuta los pods con `podbag cri serve`. Necesita la VM de Podbag en macOS o un motor Podbag con root en Linux. Cada creación descarga las imágenes del sistema (unos 560 MB).

En **Migrar**, elige motor o Kubernetes. Selecciona el origen, el recurso y el destino. Al terminar, comprueba la verificación del destino. Entre motores puedes copiar imágenes, volúmenes y contenedores detenidos. Entre clústeres puedes copiar Pods independientes, Services, Deployments y PVC de sistema de archivos. Antes de copiar, comprueba si el destino ya tiene un recurso con ese nombre. [Límites de migración](/docs/reference/#migrate-between-engines-or-kubernetes-clusters)

## Training, modelos y extensiones {#tools}

- En **Training**, elige un ejercicio. Los contenedores y volúmenes del ejercicio están en un espacio separado. Sigue los pasos y verifica cada resultado. [Prácticas de escritorio](/training/gui/)
- Busca en **Training** por el título de un módulo, el nombre de un paso o un comando como `podbag logs`. Mientras hay una sesión, la barra lateral muestra **En curso** junto a **Training**. **Contenedores de práctica** y **Volúmenes de práctica** están debajo.
- Para usar **Modelos**, instala Ollama y pulsa **Iniciar el motor**. Escribe el nombre de un modelo, descárgalo y genera texto con el formulario. Descarga el modelo de la memoria para liberar recursos. Detener el motor termina las tareas en curso. [Modelos locales](/docs/reference/#local-models)
- En **Extensiones → Instalar manifiesto**, selecciona un JSON de Podbag. Puedes activar, desactivar o eliminar la extensión instalada. Para mostrar el número de recursos del motor, la extensión necesita un permiso independiente. [Ejemplo de manifiesto](/docs/reference/#desktop-extensions)

## Ajustes, actualizaciones y CLI de Docker {#settings}

| Ajustes | Acción |
|---|---|
| Apariencia e idioma | Elige tema claro, oscuro o del sistema. Cambia el idioma de la interfaz. |
| Inicio y notificaciones | Inicia la aplicación al entrar en la sesión. Elige si quieres ver notificaciones habituales. Los errores se muestran siempre. |
| Configuración del motor | Lee y modifica el `config.toml` local. Valida los cambios o aplícalos tras validarlos. |
| Proxy del registro | Configura el reenvío de solicitudes. [Detalles del proxy](/docs/reference/#registry-proxies) |
| VM Linux | En macOS, inicia, detén o reinicia la VM y configura CPU, memoria, tiempo de inactividad, carpetas y disco. Tras un apagado por inactividad, el estado es **Modo de reposo**. Desktop pide confirmación antes de detener o reiniciar una VM que puede tener contenedores en ejecución. En Windows, consulta, inicia o detén WSL. [Detalles de la VM](/docs/reference/#macos) |
| Carpetas sincronizadas | En macOS, sincroniza carpetas del equipo con carpetas de la VM. Añade una carpeta o sincronízala en el momento. [Detalles de sincronización](/docs/reference/#synchronized-shares) |
| Acerca de y actualizaciones | Consulta las versiones de la aplicación y de la CLI. Cuando hay una versión más reciente, la barra de estado muestra un botón de actualización. Si instalaste un paquete publicado, puedes actualizar la aplicación desde Ajustes. En Arch Linux, instala el paquete nuevo con `pacman -U`. |
| Comando de terminal | Habilita el `podbag` incluido para la terminal. Consulta la ruta de una CLI instalada por separado. |
| Comando Docker | Desde la barra de estado o Ajustes, cambia el contexto de `docker` a Podbag o restaura el anterior. Si `DOCKER_HOST` está definido, la terminal sigue usando esa dirección. |

Busca ajustes por nombre o por una palabra relacionada. Si una acción falla, lee el error y comprueba el estado del motor activo.

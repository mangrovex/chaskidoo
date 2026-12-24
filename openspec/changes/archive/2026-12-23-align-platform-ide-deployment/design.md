# Design

## Context

El inicializador actual copia `.vscode` desde el scaffold y trata el puerto 8888 como “VSC Debug Port”. La compatibilidad macOS ya tiene piezas implementadas, incluida la selección AMD64 para imágenes antiguas, pero no existe un contrato OpenSpec propio. PostgreSQL local ya permanece en Docker, mientras `db_mode` se guarda como default para instancias remotas.

Nginx está entrelazado en defaults, modelos, asistentes, preflight, deploy, GUI, documentación y pruebas. A la vez, `.rkd/instance.yaml` es persistente y puede contener `proxy: nginx`; rechazar el archivo completo haría inaccesibles otros datos del entorno. Véase `proposal.md` para la motivación y los deltas en `specs/` para el comportamiento requerido.

## Goals / Non-Goals

**Goals:**

- Separar el IDE seleccionado de las plantillas genéricas y generar exactamente un conjunto de configuración.
- Mantener inicializaciones por perfil reproducibles y no interactivas.
- Distinguir valores admitidos para crear configuración de valores heredados aceptados al leerla.
- Bloquear cualquier operación nueva de nginx antes de conectar o modificar el VPS.
- Preservar el Compose local con PostgreSQL en Docker en todas las variantes.

**Non-Goals:**

- Convertir macOS en destino de despliegue VPS.
- Administrar plugins, licencias o la instalación de PyCharm.
- Borrar automáticamente sitios nginx existentes en servidores remotos.
- Cambiar la topología de PostgreSQL local o migrar bases existentes.
- Eliminar el alias de paquete interno `rocketdoo`, necesario para upstream.

## Decisions

### 1. Introducir una selección de IDE explícita y estable

El inicializador manejará un valor canónico `ide` con `vscode` y `pycharm`. El modo interactivo preguntará una vez; `chk init --ide ...` cubrirá perfiles y CI. Cuando se omita `--ide` junto con `--profile`, el default será `vscode` para conservar compatibilidad con automatizaciones existentes.

La selección se incorporará al contexto de generación, no al modelo de despliegue: el IDE es una propiedad del proyecto local y no de stage/prod.

Alternativa descartada: inferir el IDE por ejecutables instalados. Sería ambiguo en equipos con ambos IDEs y haría no reproducible el scaffold.

### 2. Generar las plantillas de IDE después del scaffold común

`.vscode` dejará de copiarse incondicionalmente. El scaffold copiará solo archivos comunes y una fase específica renderizará:

- VS Code: `.vscode/launch.json` con el flujo existente.
- PyCharm Community: `.idea/.gitignore`, archivos de módulo/proyecto portables y `.idea/runConfigurations/Odoo_Remote_Debug.xml` con puerto y mapeos relativos del proyecto.

Los archivos compartibles no contendrán rutas absolutas, intérpretes personales ni secretos. `.idea/.gitignore` y el `.gitignore` raíz excluirán al menos `workspace.xml`, `tasks.xml`, `shelf/`, `httpRequests/`, cachés, data sources y otros estados locales; la configuración de ejecución compartida permanecerá versionable.

Alternativa descartada: copiar ambas configuraciones y pedir al usuario ignorar una. Contradice la selección solicitada y aumenta snapshots y estado muerto.

### 3. Tratar la depuración como protocolo común con adaptadores de IDE

El puerto de depuración se renombrará conceptualmente de “VSC” a “Python Debug” sin cambiar su default ni publicación en Docker. Las plantillas de VS Code y PyCharm consumirán el mismo puerto y los mismos mapeos de código.

La plantilla y documentación de PyCharm describirán la conexión remota compatible con Community y cualquier paquete de depuración que deba estar presente en el contenedor, manteniendo su versión parametrizable cuando dependa de la versión del IDE. La configuración no incrustará una ruta local absoluta.

Alternativa descartada: crear un intérprete Docker remoto como requisito. Su disponibilidad cambia entre ediciones/versiones de PyCharm y no es necesaria para el contrato de conexión al depurador.

### 4. Separar proxies creables de proxies heredados

El dominio mantendrá dos conjuntos:

- `NEW_PROXIES = ("traefik",)` para prompts, defaults, CLI, GUI y escritura.
- `LEGACY_PROXIES = ("nginx",)` aceptado únicamente durante carga/normalización.

El modelo seguirá parseando `proxy: nginx` para que `status`, validación y migración puedan mostrar el entorno. Toda ruta mutante comprobará el valor antes de SSH/render/deploy y devolverá un error de migración a Traefik. Reabrir el asistente conservará el entorno hasta que el usuario confirme el cambio de proxy.

El comando heredado `chk instance nginx` podrá mantenerse temporalmente como stub de compatibilidad que termina con código no cero y sin conexión remota. El renderer/instalador nginx y sus recomendaciones se retirarán del flujo soportado; los archivos nginx ya existentes en el VPS no se tocarán.

Alternativa descartada: eliminar `nginx` del tipo de lectura. Pydantic rechazaría todo el archivo `instance.yaml`, impidiendo incluso consultar o migrar el resto de sus datos.

### 5. Traefik será implícito en proyectos nuevos

`chk init` dejará de preguntar por proxy y guardará Traefik cuando cree defaults. `chk instance init` tampoco ofrecerá nginx. La opción `--proxy`, si se conserva por compatibilidad de scripts, aceptará solo `traefik`; `--proxy nginx` fallará con explicación de migración.

Compose, preflight y despliegue nuevos seguirán una sola rama Traefik. Esto permite retirar la matriz `db_mode × proxy` y mantener solo los tres modos PostgreSQL con Traefik.

### 6. Mantener PostgreSQL local y remoto como dominios separados

El Compose local siempre conservará su servicio `db`. `db_mode` seguirá siendo un default remoto guardado en `.rkd/instance_defaults.yaml`, y `instance init` lo confirmará independientemente para stage/prod. Las tres ramas existentes `container`, `vps` y `external` permanecen en modelos y templates remotos.

La GUI y documentación usarán “PostgreSQL para stage/prod” para evitar que una persona interprete `--db-mode external` como una modificación del desarrollo local.

### 7. Formalizar macOS sin duplicar el generador

La detección existente del host seguirá centralizada y alimentará el mismo contexto de plantillas usado por Linux/WSL2. Solo se aplicarán diferencias verificables: instrucciones Homebrew, dominio local no conflictivo, exclusiones de Finder y `platform: linux/amd64` cuando la imagen carezca de ARM64.

## Risks / Trade-offs

- [PyCharm cambia el formato XML o capacidades entre versiones] → Mantener archivos mínimos, relativos y cubiertos por snapshots; documentar el flujo manual equivalente.
- [Un usuario interpreta “lectura compatible” como soporte operativo nginx] → Marcarlo como legado en status/errores y documentar claramente que no se instala ni regenera.
- [Scripts existentes pasan `--proxy nginx`] → Fallar temprano con mensaje de migración, sin efectos remotos ni fallback silencioso.
- [Retirar una rama de proxy rompe fixtures amplias] → Reducir la matriz de pruebas a tres modos PostgreSQL con Traefik y añadir pruebas específicas de lectura nginx heredada.
- [El scaffold sobrescribe configuración IDE existente] → Respetar la semántica actual de `--force`; sin ella, conservar archivos existentes y reportar el conflicto.
- [Cambios upstream vuelven a introducir nginx o `.vscode` incondicional] → Cubrir invariantes en OpenSpec y pruebas de contrato/snapshots.

## Migration Plan

1. Añadir primero el modelo `ide`, plantillas selectivas y pruebas sin retirar las rutas existentes.
2. Cambiar defaults y asistentes para crear exclusivamente Traefik; mantener parsing de nginx heredado.
3. Añadir guardas sin efectos laterales y el mensaje de migración; convertir el comando nginx en stub o retirarlo de la ayuda pública.
4. Eliminar renderer, instalación, recomendaciones y documentación de nginx una vez que ninguna ruta nueva los invoque.
5. Actualizar snapshots, GUI, documentación y matrices de CI.
6. Validar una configuración heredada nginx mediante comandos de lectura y verificar que ninguna operación contacte el VPS.

Rollback: restaurar prompts y ramas mutantes de nginx desde el commit anterior. Los archivos heredados no se reescriben durante la migración, por lo que el rollback no requiere transformar `instance.yaml`.

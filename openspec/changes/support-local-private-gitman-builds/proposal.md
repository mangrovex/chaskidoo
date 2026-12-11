# Soportar builds locales de Gitman privado

## Por qué

Los proyectos creados con `chk init --profile` generan un Dockerfile que copia `install_dependencies.sh`, pero no
materializan ese archivo en el proyecto. El primer build falla antes de ejecutar Gitman. Además, los builds locales de
`chk up` y `chk build` no reenvían el agente SSH, por lo que un repositorio privado declarado con URL SSH no puede
descargarse aunque la llave esté cargada.

## Debe existir

Sí. `chk init --profile` debe producir un proyecto construible y la guía de Gitman promete repositorios privados sin
copiar llaves ni tokens dentro de la imagen.

## Qué cambia

- Copiar `install_dependencies.sh` desde la plantilla en toda inicialización de proyecto.
- Ejecutar Gitman con un mount SSH opcional de BuildKit.
- Detectar URLs SSH en `gitman.yaml` y pasar `--ssh default` desde `chk up` y ambas variantes de `chk build`.
- Fallar anticipadamente con una instrucción clara cuando no existe un agente SSH disponible.
- Añadir pruebas y actualizar la guía de addons privados.

## Fuera de alcance

- Solicitar o guardar usuario, contraseña, token o llave privada de GitHub.
- Cambiar el flujo de despliegue remoto de `chk instance deploy`.
- Autenticar repositorios privados declarados mediante HTTPS.

## Riesgos

- Un build adicional antes de `chk up` puede aumentar el tiempo; Docker reutiliza la caché.
- La confianza inicial del host SSH usa `StrictHostKeyChecking=accept-new`; la documentación explica cómo verificar la
  conexión antes de construir.

## Impacto

- Generación de proyectos, Dockerfile local, comandos Docker, pruebas y documentación Gitman.
- Nueva versión pública 0.1.3 en TestPyPI y PyPI.
- Sin dependencias Python nuevas ni almacenamiento de secretos.

# Documentar PostgreSQL en el VPS con Ubuntu

## Por qué

La guía explica qué automatiza `db_mode: vps`, pero no muestra el proceso de instalación en Ubuntu ni la configuración
de Docker Compose necesaria para conectar Odoo con PostgreSQL en el host.

## Debe existir

Sí. `vps` es un modo soportado y una instalación manual incompleta puede exponer PostgreSQL a Internet o impedir que el
contenedor alcance el servicio.

## Qué cambia

- Documentar la configuración recomendada en `.rkd/instance.yaml` y el despliegue con `chk`.
- Añadir la instalación manual mediante los repositorios de Ubuntu o PGDG.
- Explicar `listen_addresses`, `pg_hba.conf`, UFW, el rol y las verificaciones.
- Mostrar el equivalente generado en Compose y aclarar que el Dockerfile estándar no cambia.
- Diferenciar el PostgreSQL local que siempre crea `chk init` del modo sugerido para stage/prod mediante
  `--db-mode` y confirmado en `chk instance init`.

## Fuera de alcance

- Modificar la automatización existente de PostgreSQL.
- Instalar PostgreSQL en un VPS real.
- Cubrir sistemas distintos de Debian/Ubuntu.

## Riesgos

- Una regla de red demasiado amplia expondría la base; la guía restringe escucha, HBA y firewall a la red de Docker.
- Una imagen Odoo personalizada podría carecer de clientes PostgreSQL; la guía identifica ese caso excepcional.

## Impacto

- `docs/despliegue/postgresql.md`, `docs/primeros-pasos.md` y `docs/comandos.md`.
- Sin cambios de código, dependencias ni plantillas.

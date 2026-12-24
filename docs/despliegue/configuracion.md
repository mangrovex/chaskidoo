# Configuración: `.rkd/instance.yaml`

`chk instance init` escribe este archivo; puedes editarlo a mano. Un archivo del Rocketdoo original
(sin `proxy` ni `db_mode`) sigue funcionando: equivale a `container` + `traefik`.

!!! danger "Archivo sensible"
    El asistente puede guardar `admin_passwd` en `.rkd/instance.yaml`. El archivo real está ignorado por Git: no lo
    publiques ni copies su contenido a incidencias. Los ejemplos de esta documentación omiten secretos.

```yaml
environments:
  stage:
    type: docker
    vps: {host: 203.0.113.10, port: 22, user: ubuntu, auth_method: ssh_key, ssh_key: ~/.ssh/id_ed25519}
    odoo_version: "19.0"
    domain: stage.cliente.com
    letsencrypt_email: soporte@cliente.com
    proxy: traefik
    db_mode: vps
    db_version: "16"
    db_user: odoo_stage
    db_name: cliente_stage
    use_enterprise: true
    enterprise_source: rsync
    use_gitman: true
    gitman_config: gitman.yaml
    remote_path: /opt/odoo-stage
  prod:
    type: docker
    vps: {host: 203.0.113.20, user: ubuntu, auth_method: ssh_key, ssh_key: ~/.ssh/id_ed25519}
    odoo_version: "19.0"
    domain: erp.cliente.com
    letsencrypt_email: soporte@cliente.com
    proxy: traefik
    db_mode: external
    db_host: pg.cliente.com
    db_sslmode: require
    db_max_connections: 200
    db_version: "16"
```

## Campos

| Campo | Valores | Para qué |
|---|---|---|
| `type` | `docker`, `native` | `native` instala los paquetes de Odoo sin Docker (sin proxy) |
| `vps` | `host`, `port`, `user`, `auth_method`, `ssh_key` o `password` | Conexión SSH; `password` puede ser `${VARIABLE}` |
| `odoo_version`, `odoo_tag` | `19.0`… | Versión e imagen base |
| `domain`, `letsencrypt_email` | | Dominio público y correo del certificado (`traefik_email` también se acepta) |
| `proxy` | `traefik`; `nginx` solo lectura heredada | [Proxy](proxy.md) |
| `host_http_port`, `host_gevent_port` | puerto | Campos heredados que se conservan al leer nginx; no se generan |
| `db_mode` | `container`, `vps`, `external` | [PostgreSQL](postgresql.md) |
| `db_host`, `db_port`, `db_sslmode`, `db_max_connections` | | Solo `external` (`db_port` también en `vps`) |
| `db_version` | `16`… | Imagen postgres, versión a instalar en el VPS o versión del servidor externo |
| `db_user`, `db_name` | identificadores | Rol y base; por defecto `odoo_<env>` |
| `pg_profile` | `small`, `medium`, `large` | Solo `container` |
| `seed_database` | nombre de una base local | Restaurarla en el primer despliegue |
| `use_enterprise`, `enterprise_source` | `rsync`, `clone` | Copiar `enterprise/` o clonarlo en el VPS con tu agente SSH |
| `use_gitman`, `gitman_config` | `true`, ruta local | Descarga [repositorios de addons con Gitman](addons-gitman.md) y los añade a `addons_path` |
| `remote_path` | ruta | Carpeta del entorno en el VPS |

## Secretos

`.rkd/secrets/instance_<env>_db.env` (0600, ignorado por git):

| Clave | Qué es |
|---|---|
| `ODOO_PG_PASS` | Contraseña del rol de PostgreSQL |
| `ODOO_ADMIN_PASSWD` | Contraseña maestra de Odoo |
| `ODOO_ADMIN_LOGIN_PASSWD` | Contraseña del usuario `admin` |

Los archivos de `.rkd/secrets/` deben conservar permisos restringidos y nunca confirmarse en Git. Para PostgreSQL
externo también puedes proporcionar `INSTANCE_STAGE_DB_PASSWORD` o `INSTANCE_PROD_DB_PASSWORD` en el entorno.

Un entorno antiguo con `proxy: nginx` se carga sin pérdida, pero cualquier despliegue o importación se bloquea antes
de SSH. Sigue la [migración manual a Traefik](nginx-to-traefik.md); Chaskidoo nunca elimina nginx remoto.

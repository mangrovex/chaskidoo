# PostgreSQL

El entorno local creado por `chk init` **siempre ejecuta PostgreSQL en Docker**. La opción `--db-mode` no cambia ese
Compose local: únicamente guarda el valor que `chk instance init` propondrá después para los entornos de despliegue
stage y prod.

```bash
chk init --profile odoo19-ee --db-mode vps --proxy traefik
chk up -d                                   # local: Odoo + PostgreSQL en Docker
chk instance init                           # stage/prod: propone PostgreSQL en el VPS
```

`chk init` guarda la elección en `.rkd/instance_defaults.yaml`. Durante `chk instance init` puedes confirmarla o elegir
otro modo para cada entorno; el valor efectivo del despliegue queda en `.rkd/instance.yaml`.

| Archivo | Alcance | Efecto de `db_mode: vps` |
|---|---|---|
| `docker-compose.yaml` | Desarrollo local | Ninguno: conserva el servicio `db` con PostgreSQL |
| `.rkd/instance_defaults.yaml` | Valores sugeridos | Hace que `chk instance init` proponga `vps` |
| `.rkd/instance.yaml` | Stage y producción | Hace que `chk instance deploy` instale PostgreSQL en el VPS |

En stage y prod, cada entorno elige dónde corre su base de datos con `db_mode`:

| `db_mode` | Dónde | Quién lo administra |
|---|---|---|
| `container` | Contenedor `postgres` dentro del compose del entorno | Chaskidoo |
| `vps` | Instalado en el mismo VPS, fuera de Docker | Chaskidoo lo instala y configura |
| `external` | Otro servidor o servicio gestionado | Tú o tu proveedor |

## En Docker (`container`)

El comportamiento original de Rocketdoo. Útil para stage o para instalaciones pequeñas.
El perfil de recursos (`pg_profile`: small, medium, large) ajusta `shared_buffers`, `work_mem` y conexiones.

## En el VPS (`vps`)

Esta modalidad instala PostgreSQL directamente en Ubuntu y mantiene Odoo dentro de Docker. Es la opción indicada cuando
la base debe sobrevivir y administrarse independientemente del ciclo de vida de los contenedores, pero permanecer en el
mismo servidor.

### Configuración recomendada con Chaskidoo

Primero ejecuta `chk instance init` y confirma **En el VPS** para el entorno correspondiente. El asistente escribe una
configuración como esta en `.rkd/instance.yaml`:

```yaml
environments:
  prod:
    type: docker
    vps:
      host: 203.0.113.20
      user: ubuntu
      auth_method: ssh_key
      ssh_key: ~/.ssh/id_ed25519
    domain: erp.cliente.com
    db_mode: vps
    db_version: "16"
    db_port: 5432
    db_user: odoo_prod
    db_name: cliente_prod
```

El usuario SSH debe ser `root` o tener `sudo` sin contraseña. Después ejecuta:

```bash
chk instance deploy --env prod --dry-run
chk instance deploy --env prod
```

En cada despliegue, Chaskidoo ejecuta en el VPS un script idempotente que:

1. Instala PostgreSQL si no existe, en la versión de `db_version`. Si la distribución no la tiene,
   habilita el repositorio oficial apt.postgresql.org.
2. Escucha en `localhost` y en la IP del bridge de Docker, a donde apunta `host.docker.internal` dentro de los contenedores.
3. Agrega en `pg_hba.conf` el acceso del rol desde las redes de Docker (`172.16.0.0/12`).
4. Si UFW está activo, abre el puerto solo para esas redes.
5. Hace que PostgreSQL arranque después de Docker.
6. Crea el rol con `LOGIN CREATEDB` o actualiza su contraseña.

La contraseña se genera en el primer despliegue y se guarda en `.rkd/secrets/instance_<env>_db.env`.
Stage y prod en el mismo VPS comparten el cluster, cada uno con su rol y su base.

!!! warning "No expongas PostgreSQL a Internet"
    Chaskidoo escucha únicamente en `localhost` y en el gateway del bridge de Docker. No cambies
    `listen_addresses` a `*` ni abras el puerto 5432 para `0.0.0.0/0`.

### Instalación manual en Ubuntu

No es necesaria cuando usas `chk instance deploy`: se documenta para preparar o auditar un VPS manualmente.
Ubuntu incluye PostgreSQL en sus repositorios:

```bash
sudo apt update
sudo apt install -y postgresql
sudo systemctl enable --now postgresql
```

Si necesitas una versión concreta que Ubuntu no ofrece, habilita el repositorio oficial PGDG e instala el paquete de esa
versión (sustituye `16` por la versión configurada en `db_version`):

```bash
sudo apt install -y postgresql-common
sudo /usr/share/postgresql-common/pgdg/apt.postgresql.org.sh
sudo apt update
sudo apt install -y postgresql-16
```

Comprueba el servicio y localiza el cluster activo:

```bash
sudo systemctl status postgresql --no-pager
sudo pg_lsclusters
docker network inspect bridge --format '{{(index .IPAM.Config 0).Gateway}}'
```

En Ubuntu, los archivos suelen estar en `/etc/postgresql/<versión>/main/`. Para reproducir manualmente la configuración
de Chaskidoo:

1. Añade a `postgresql.conf` (o a un archivo dentro de `conf.d/`) el gateway obtenido, por ejemplo:

    ```ini
    listen_addresses = 'localhost,172.17.0.1'
    port = 5432
    ```

2. Autoriza en `pg_hba.conf` solo el rol y las redes privadas de Docker:

    ```text
    host all odoo_prod 172.16.0.0/12 scram-sha-256
    ```

3. Crea el rol sin poner la contraseña en el historial del shell:

    ```bash
    sudo -u postgres createuser --login --createdb --pwprompt odoo_prod
    ```

4. Reinicia PostgreSQL y, si UFW está activo, limita el acceso al rango de Docker:

    ```bash
    sudo systemctl restart postgresql
    sudo ufw allow from 172.16.0.0/12 to any port 5432 proto tcp
    sudo ss -ltnp | grep ':5432'
    ```

Consulta también la [instalación oficial de PostgreSQL en Ubuntu](https://www.postgresql.org/download/linux/ubuntu/),
la referencia de [`listen_addresses`](https://www.postgresql.org/docs/current/runtime-config-connection.html) y la de
[`pg_hba.conf`](https://www.postgresql.org/docs/current/auth-pg-hba-conf.html).

### Qué cambia en Docker Compose

Chaskidoo genera esta configuración automáticamente. Con `db_mode: vps`:

- no crea el servicio `db` ni su volumen;
- no añade `depends_on: db` al servicio `web`;
- asigna `db_host = host.docker.internal` en `odoo.conf`;
- monta un secreto `pgpass` con permisos restringidos para las herramientas PostgreSQL;
- mapea `host.docker.internal` al gateway del host mediante `host-gateway`.

El equivalente mínimo en un Compose mantenido manualmente es:

```yaml
services:
  web:
    extra_hosts:
      - "host.docker.internal:host-gateway"
    environment:
      PGHOST: host.docker.internal
      PGPORT: 5432
      PGUSER: odoo_prod
      PGSSLMODE: prefer
      PGPASSFILE: /run/secrets/pgpass
    secrets:
      - pgpass

secrets:
  pgpass:
    file: ./pgpass
```

El archivo `pgpass` usa el formato siguiente y debe quedar fuera de Git:

```text
host.docker.internal:5432:*:odoo_prod:CONTRASEÑA
```

Odoo obtiene `db_host`, `db_port`, `db_user`, `db_password` y `db_sslmode` de `odoo.conf`; las variables `PG*` y
`pgpass` se usan en los contenedores efímeros que ejecutan `psql`, `createdb` y `pg_restore`. Docker documenta el mapeo
en [Networking in Compose](https://docs.docker.com/compose/how-tos/networking/#use-a-pre-existing-network).

### ¿Hay que modificar el Dockerfile?

No. La imagen oficial `odoo:<versión>` usada por Chaskidoo ya contiene los clientes PostgreSQL necesarios y la conexión
al host se resuelve en tiempo de ejecución con Compose. Solo una imagen base personalizada que no incluya `psql`,
`createdb`, `pg_restore` y `pg_isready` necesitaría instalar `postgresql-client`; no instales el servidor PostgreSQL
dentro de la imagen de Odoo.

## Externo (`external`)

```yaml
db_mode: external
db_host: pg.cliente.com
db_port: 5432
db_sslmode: require      # disable | allow | prefer | require | verify-ca | verify-full
db_max_connections: 200  # max_connections del servidor, para calcular db_maxconn
db_version: "16"
```

Antes del despliegue:

- Crea el rol: `CREATE ROLE odoo_prod LOGIN PASSWORD '…';`
- Dale `CREATEDB`, o crea la base con `OWNER odoo_prod`.
- Permite la IP del VPS en `pg_hba.conf` o en el firewall del servicio.

La contraseña no va en `instance.yaml`: el asistente la guarda en `.rkd/secrets/`, o se pasa al desplegar:

```bash
read -s INSTANCE_PROD_DB_PASSWORD
export INSTANCE_PROD_DB_PASSWORD
chk instance deploy --env prod
```

## Cómo se conecta Odoo

Con `vps` o `external` no hay servicio `db` en el compose. Odoo lee `db_host`, `db_port` y `db_sslmode` de su
`odoo.conf`, y `dbfilter` limita la instancia a su propia base. Las herramientas `psql`, `createdb` y `pg_restore`
corren en contenedores efímeros de la misma imagen de Odoo, con un archivo `pgpass` (permisos 0600).

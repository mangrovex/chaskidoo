# Instalación

Chaskidoo necesita **Python 3.10 o superior** y **Docker** con el plugin `compose` en tu máquina.
Los servidores (VPS) donde despliegas deben ser Debian o Ubuntu con Docker.

=== "Linux"

    ```bash
    sudo apt update
    sudo apt install pipx rsync openssh-client
    pipx ensurepath
    pipx install 'chaskidoo==0.1.4'
    ```

    `pipx` crea un entorno virtual exclusivo para Chaskidoo y publica el comando `chk` en tu `PATH`. Cierra y vuelve a
    abrir la terminal después de `pipx ensurepath` si `chk` todavía no aparece.

    En Ubuntu, sigue la sección [Instalar Docker Engine en Ubuntu](#instalar-docker-engine-en-ubuntu). Para otras
    distribuciones, consulta la guía oficial de Docker Engine.

=== "macOS"

    ```bash
    brew install pipx
    pipx ensurepath
    pipx install 'chaskidoo==0.1.4'
    ```

    Docker: Docker Desktop, OrbStack o Colima. `rsync` y `ssh` vienen con macOS.
    Detalles para Apple Silicon en [macOS](macos.md).

=== "Windows (WSL2)"

    Instala Docker Desktop con integración WSL2 y, dentro de tu distribución WSL:

    ```bash
    sudo apt install pipx rsync
    pipx ensurepath
    pipx install 'chaskidoo==0.1.4'
    ```

## Instalar Docker Engine en Ubuntu

La forma recomendada es configurar el repositorio APT oficial de Docker e instalar Docker Engine junto con Buildx y el
plugin Compose. Los comandos siguientes siguen la
[documentación oficial de Docker Engine para Ubuntu](https://docs.docker.com/engine/install/ubuntu/).

### 1. Revisar y retirar paquetes conflictivos

Docker recomienda retirar los paquetes no oficiales que puedan entrar en conflicto con `docker-ce`. Revisa la lista
antes de confirmar; este paso no elimina automáticamente imágenes, contenedores, volúmenes ni redes guardados en
`/var/lib/docker/`.

```bash
sudo apt remove $(dpkg --get-selections \
  docker.io docker-compose docker-compose-v2 docker-doc docker-buildx \
  podman-docker containerd runc | cut -f1)
```

Si ninguno está instalado, APT puede indicarlo y puedes continuar.

### 2. Configurar la clave y el repositorio oficial

```bash
sudo apt update
sudo apt install ca-certificates curl
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg \
  -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF

sudo apt update
```

### 3. Instalar Docker Engine y los plugins

```bash
sudo apt install docker-ce docker-ce-cli containerd.io \
  docker-buildx-plugin docker-compose-plugin
```

Comprueba el servicio y ejecuta la imagen de prueba:

```bash
sudo systemctl status docker
sudo docker run hello-world
sudo docker compose version
```

Si el servicio no está activo, inícialo con `sudo systemctl start docker`.

### 4. Usar Docker sin `sudo` (opcional)

```bash
sudo groupadd --force docker
sudo usermod -aG docker "$USER"
```

Cierra sesión y vuelve a entrar para actualizar la pertenencia al grupo. Como alternativa para la terminal actual,
ejecuta `newgrp docker`. Después verifica:

```bash
docker run hello-world
docker compose version
```

!!! warning "El grupo docker concede privilegios equivalentes a root"
    Cualquier miembro puede controlar el daemon y obtener acceso privilegiado al host. Consulta los
    [pasos posteriores oficiales](https://docs.docker.com/engine/install/linux-postinstall/) y considera el
    [modo rootless](https://docs.docker.com/engine/security/rootless/) si necesitas un aislamiento distinto.

!!! warning "Docker y UFW"
    Los puertos publicados por contenedores pueden eludir reglas de UFW o firewalld. Revisa la
    [documentación de Docker sobre firewalls](https://docs.docker.com/engine/network/packet-filtering-firewalls/)
    antes de exponer servicios en un servidor.

Comprueba la instalación:

```bash
chk --version
```

Para esta documentación se espera `Chaskidoo, version 0.1.4`. Sin fijar versión, `pipx` instala la publicación más
reciente; el código documentado se puede consultar en el [tag v0.1.4](https://github.com/mangrovex/chaskidoo/tree/v0.1.4).

!!! tip "Contraseña en lugar de llave SSH"
    Si un VPS se conecta con contraseña y no con llave, instala `sshpass`
    (`sudo apt install sshpass` o `brew install sshpass`). Con llaves SSH no hace falta.

## Desde el código fuente

```bash
git clone https://github.com/mangrovex/chaskidoo.git
cd chaskidoo
pipx install -e .
```

## Actualizar

```bash
pipx upgrade chaskidoo
chk --version
```

## Ubuntu/Debian: `RECORD file not found`

Si instalas con `pip install chaskidoo` sobre el Python administrado por Ubuntu, puedes encontrar un error como este:

```text
ERROR: Cannot uninstall typing_extensions 4.10.0, RECORD file not found.
Hint: The package was installed by debian.
```

No es una incompatibilidad con Python 3.12 ni un wheel defectuoso de Chaskidoo. Ubuntu instaló `typing_extensions`
mediante APT y `pip` intenta actualizarlo porque las versiones actuales de Pydantic y FastAPI requieren una versión más
reciente. Los paquetes instalados por Debian no siempre incluyen el archivo `RECORD` que `pip` necesita para
desinstalarlos.

No elimines `python3-typing-extensions` y no uses `sudo pip`. Instala Chaskidoo de forma aislada:

```bash
sudo apt update
sudo apt install pipx
pipx ensurepath
pipx install chaskidoo
```

Si habías creado una instalación parcial con pip, no necesitas repararla para que funcione la instalación de `pipx`:
ambos entornos son independientes. La guía de empaquetado de Python también recomienda
[`pipx` para aplicaciones de línea de comandos](https://packaging.python.org/en/latest/guides/installing-stand-alone-command-line-tools/)
porque evita conflictos con dependencias del sistema.

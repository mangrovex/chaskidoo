# Diseño

## Decisiones

1. La guía usa `gitman.yaml` como fuente única para local, stage y producción, evitando listas de repositorios duplicadas.
2. Los repositorios privados se autentican con agente SSH y BuildKit; se descartan tokens en URL y llaves copiadas.
3. La documentación distingue el flujo local del despliegue porque sus Dockerfiles se generan por rutas diferentes.
4. Se explicitan las limitaciones actuales sin prometer automatización que el código todavía no realiza.

## Seguridad

La guía no contiene credenciales reales y recomienda llaves de solo lectura. El reenvío del agente permite clonar durante
la construcción sin persistir la llave privada en el contexto, la imagen ni el VPS.

## Compatibilidad

Los ejemplos usan Odoo 19 y la rama `19.0`; la estructura se aplica también a las demás versiones soportadas cambiando
`rev` por una rama compatible.

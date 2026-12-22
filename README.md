# odoo-claude-skills

Habilidades (skills) de [Claude Code](https://claude.com/claude-code) para trabajar con Odoo **sin romper producción**. Salieron del trabajo diario de soporte funcional y migración; aquí están en versión genérica.

| Habilidad | Para qué |
|---|---|
| `odoo-solo-lectura` | Conectarse a cualquier Odoo por JSON-RPC con escritura bloqueada por defecto, respaldo antes de cambiar y errores conocidos de la API |
| `soporte-erp-respuestas` | Investigar un ticket y redactar la respuesta al usuario: qué pasó, sin prometer correcciones ni asumir responsabilidades ajenas |
| `notas-chatter-sin-html` | Dejar notas internas en el chatter sin que se vea el HTML, adjuntos y actividades |

## Instalar

Copiar la carpeta de la habilidad a `~/.claude/skills/` (o enlazarla). Claude la usa cuando el pedido coincide con su descripción.

## Principios

1. Producción = solo lectura. Cualquier cambio se describe exacto y espera el "sí" de una persona.
2. Respaldo JSON de los valores originales antes de cambiar, y verificación después.
3. Pruebas en staging, no en producción.
4. Las claves nunca se guardan en archivos del repo: van por variable de entorno o un archivo temporal fuera del repo. `revisar_secretos.py` lo comprueba antes de cada commit.

Licencia MIT.

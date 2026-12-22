---
name: odoo-solo-lectura
description: Conectarse a una base de Odoo (16, 17 o 20) por JSON-RPC para consultar datos con la escritura bloqueada por defecto, guardar respaldo antes de cualquier cambio autorizado y evitar los errores conocidos de la API. Úsala antes de leer o tocar cualquier Odoo, sobre todo si es producción.
---

# Odoo en solo lectura

## Reglas
1. **Producción = solo lectura**: `search`, `search_read`, `read`, `read_group`, `fields_get`, `search_count`. Cualquier otro método (crear, escribir, borrar, acciones o botones) se describe exacto —modelo, ids, campos, valores— y espera el "sí" de la persona. Un "sí" no cubre otros cambios.
2. **Respaldo antes de cambiar**, también en staging: JSON con los valores originales; después del cambio, volver a leer y verificar.
3. **Nada de deducciones**: si algo no se puede comprobar con datos, se dice y se propone probarlo en staging.
4. **Claves**: nunca impresas, nunca en archivos del repo ni en la memoria. Variable de entorno `ODOO_CLAVE` o archivo temporal.
5. **Horas**: la API devuelve UTC.

## Conexión
`scripts/odoo_rpc.py`:

```bash
export ODOO_CLAVE=...   # o --clave archivo
python scripts/odoo_rpc.py --url https://tu.odoo.com --db tu_base --uid 2 \
  res.partner search_read '[[["is_company","=",true]]]' '{"fields":["name"],"limit":5}'
```

El script rechaza métodos de escritura salvo `--permitir-escritura`.

## Errores conocidos
- Opciones como argumento posicional → `Invalid field 'fields'`: van en kwargs.
- Dominio con doble corchete → `IndexError`.
- `create` devuelve lista en Odoo 17.
- `write` recibe `[ids, vals]` como dos argumentos.
- Métodos con guion bajo no se llaman por RPC: usar el asistente público.
- `uid=False` sin error con claves nuevas: acceso a base de datos externa apagado.
- `message_post` escapa el HTML: ver `notas-chatter-sin-html`.
- Archivados: `active_test: False`.
- Traducibles: `context: {lang: 'es_CO'}` (o el idioma del usuario).
- `read_group` en Odoo 20 exige `aggregates`.

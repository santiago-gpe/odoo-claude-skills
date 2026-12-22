---
name: notas-chatter-sin-html
description: Publicar notas internas, adjuntos y cerrar actividades en el chatter de Odoo (tareas, tickets, cualquier registro con chatter) por API sin que el texto quede con etiquetas HTML visibles. Úsala cuando pidan "deja la nota", "adjunta esto a la tarea", "marca hecha la actividad".
---

# Notas en el chatter sin HTML visible

Publicar es un cambio: solo con el "sí" explícito de la persona para esa nota.

## Escribir la nota
- Contexto y lo hecho, corto, en lenguaje natural, con fechas y quién lo definió.
- Sin plan de acción ni próximos pasos: eso va en las actividades.
- Sin IDs técnicos. Evidencia al final.

## Publicar
`message_post` por RPC recibe el cuerpo como texto y lo escapa: en pantalla se ven `<p>` y `<b>`. Opciones:
1. Crear el mensaje directamente:
   ```python
   x('mail.message', 'create', [{
       'model': 'project.task', 'res_id': TAREA,
       'body': '<p>Texto con <b>formato</b></p>',
       'message_type': 'comment',
       'subtype_id': ID_DEL_SUBTIPO_NOTA,   # mail.mt_note: no notifica a nadie
       'author_id': PARTNER_DEL_AUTOR,
   }])
   ```
2. O publicar texto plano, sin etiquetas.

Después, volver a leer el `body`: si contiene `&lt;`, corregirlo con `write` en ese mensaje.

## Adjuntos
Crear `ir.attachment` (`name`, `datas` en base64, `res_model`, `res_id`) y enlazarlo al mensaje con `attachment_ids: [(4, id)]`.

## Actividades
Leer primero qué dice la actividad (resumen y nota). Marcar hecha con `action_feedback` y un comentario corto con la evidencia. No mover etapas sin pedido.

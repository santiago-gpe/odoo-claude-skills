---
name: soporte-erp-respuestas
description: Revisar un ticket de soporte ERP (Odoo) en solo lectura, investigar qué pasó con datos reales y redactar la respuesta, seguimiento o cierre para el usuario, sin prometer correcciones ni asumir responsabilidades de otras áreas. Úsala cuando pidan "revisa este ticket", "ayúdame a responder", "dame el mensaje de cierre".
---

# Respuestas de soporte ERP

Soporte ERP guía; las áreas deciden y ejecutan. Cuando un mensaje sugiere correcciones con efecto contable o de inventario que nadie validó, la responsabilidad termina en soporte.

## 1. Investigar
- Ticket completo (datos, etiquetas, SLA, chatter) y el registro del que habla, en solo lectura (`odoo-solo-lectura`).
- Quién hizo qué sale del historial (chatter, seguimiento de cambios), no de "último en modificar".
- Si hay que reproducir algo, en staging.

## 2. Entregar a quien atiende
Conclusión en 2–3 líneas con la evidencia; aparte, lo técnico (causa, cómo se corregiría, riesgos). Luego el texto para el usuario.

## 3. Texto para el usuario
- Solo qué pasó, con enlaces a los documentos.
- Sin verbos de acción propios ("ajustamos", "publicamos", "necesitamos que nos confirme"). Si hay opciones, como hechos: "se puede…", "lo define el área contable".
- No afirmar causas sin confirmar. No justificar con tiempos de servicio.
- Texto plano, listo para pegar en el chatter.

Plantilla de cierre:

```
Hola @Nombre, buen día.
[Opcional: Hacemos seguimiento a <asunto>. Quisiéramos confirmar si…]
Por el momento daremos cierre a este ticket; sin embargo, quedo atento para retomarlo cuando lo requieran. Solo deben responder por este medio.
Cordial saludo.
```

## 4. Publicar
Solo cuando la persona lo pida explícitamente. "Listo" no es "publícalo".

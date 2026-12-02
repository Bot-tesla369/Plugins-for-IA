---
name: creator-skill
description: Crea, revisa y mejora skills de agentes. Úsala cuando el usuario pida crear una skill, definir una nueva habilidad, mejorar esta skill o revisar SKILL.md.
---

# Crear o mejorar una skill

Si el trabajo es puntual, resuélvelo directamente. Si una skill existente ya cubre el flujo, úsala o propón el ajuste concreto que le falte.

1. Identifica la tarea recurrente, el agente de destino y el resultado verificable. Anota dos o tres peticiones que deberían activar la skill y una similar que queda fuera. Para una revisión, conserva un ejemplo del fallo original.
2. Elige una responsabilidad y un nombre en kebab-case que coincida con la carpeta. Ubica la skill según el agente y el proyecto. Consulta [Anatomía de una skill](references/anatomia-skill.md).
3. Redacta `description` con la acción, el resultado y las peticiones que justifican usarla. Consulta [Cómo escribir la descripción](references/escribir-descripcion.md).
4. Escribe instrucciones en imperativo. Indica qué datos hacen falta, qué hacer en orden, cuándo detenerse y cómo comprobar el entregable. Adapta la [plantilla](templates/SKILL.template.md).
5. Mueve los detalles de consulta a `references/`, los archivos que se rellenan o copian a `templates/` y las operaciones deterministas repetibles a `scripts/`. Enlaza cada recurso desde el paso que lo necesita.
6. Ejecuta [`validar_skill.sh`](scripts/validar_skill.sh) con la carpeta de la skill como argumento. Corrige los fallos y aplica la [lista de calidad](references/checklist-calidad.md).
7. Contrasta las peticiones iniciales con la descripción y las instrucciones. Si puedes ejecutar el agente de destino, prueba en una sesión nueva la petición típica y la que queda fuera. Registra si verificaste descubrimiento, activación o resultado.
8. Actualiza el README del proyecto si cataloga sus skills. Registra la skill en el manifiesto solo si el formato y la estructura del proyecto lo requieren.

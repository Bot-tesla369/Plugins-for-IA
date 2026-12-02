---
name: prompt-generator
description: Redacta y mejora instrucciones listas para otro agente. Úsala cuando el usuario pida «genera un prompt», «mejora este prompt» o un prompt para otro agente.
---

# Generar un prompt

1. Identifica qué tiene que lograr el agente destinatario, en qué cliente se ejecutará y qué entregable debe producir. Al mejorar un prompt existente, conserva las decisiones del usuario y aplica sus aclaraciones más recientes.
2. Recopila las rutas, archivos, restricciones y preferencias confirmadas que el agente necesite. Pregunta antes si falta un dato que cambia el alcance o vuelve ambiguo el criterio de entrega.
3. Rellena la [plantilla](templates/prompt.template.md). Elimina campos vacíos y añade únicamente instrucciones que cambien el trabajo.
4. Aplica [las comprobaciones](references/buenas-practicas.md) para encontrar pasos imposibles de verificar, permisos ambiguos o supuestos sin respaldo.
5. Entrega el prompt en un bloque de código listo para copiar. Si el prompt contiene bloques internos, usa una cerca exterior más larga para conservarlos.

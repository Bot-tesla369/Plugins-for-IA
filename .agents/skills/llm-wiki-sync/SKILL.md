---
name: llm-wiki-sync
description: Sincroniza la Wiki existente al cerrar una iteración o un release. Registra cambios, estructura y verificaciones reales, incluidos los metadatos del APK si corresponde.
---

# Sincronizar la Wiki

1. Identifica la Wiki y sus reglas en las instrucciones del proyecto. Para la estructura de dos archivos, consulta `Wiki/README.md` y `Wiki/REGISTRO.md`. En proyectos existentes con otra estructura, usa la ubicación y las convenciones vigentes.
2. Reúne los cambios, el árbol real y las comprobaciones ejecutadas. Si hubo un release Android, registra el nombre y tamaño del APK, `versionName`, `versionCode`, `applicationId`, `minSdk`, `targetSdk` y el estado de la firma según la evidencia disponible. Distingue JUnit, lint, comprobaciones del artefacto, emulador y dispositivo físico.
3. Actualiza las páginas existentes. En la Wiki de dos archivos, pon en `README.md` el estado útil para retomar el trabajo y conserva el árbol al final en un bloque `text`. Añade en `REGISTRO.md` una entrada fechada con cambios, decisiones y verificaciones. Usa lenguaje directo y evita repetir información. Limita esta Wiki a esos dos archivos.
4. Comprueba nombres, cifras y enlaces relativos. Indica qué quedó pendiente y protege rutas personales, credenciales y datos privados en la documentación pública.

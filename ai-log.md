# Bitácora de IA

Esta bitácora registra cómo trabajaste con el agente durante el laboratorio: qué le pediste, qué propuso, qué decidiste y cómo lo comprobaste. No se evalúa cuánto código escribió la IA, sino tu criterio: por qué aceptaste, rechazaste o ajustaste cada propuesta. Agrega una entrada por cada tarea del laboratorio y otra cada vez que deshagas un cambio del agente.

## Plantilla

Copia este bloque para cada entrada nueva:

```markdown
### Entrada N

- **Fecha:** AAAA-MM-DD
- **Paso del laboratorio:** (por ejemplo: Tarea A, Tarea B con SDD, Tarea B con ODD)
- **Prompt clave (literal):**
  > Pega aquí el prompt exacto que usaste.
- **Qué propuso el agente:** resumen en una o dos líneas. ¿Clasificó el trabajo como pequeño o sustancial? ¿Creó documentos?
- **Decisión:** aceptado / rechazado / ajustado. Por qué: ...
- **Cómo lo verifiqué:** tests (`python -m pytest`), navegador (`python servidor.py`), lectura del cambio...
```

## Ejemplo

### Entrada 1

- **Fecha:** el día del laboratorio
- **Paso del laboratorio:** Tarea A
- **Prompt clave (literal):**
  > Corrige el bug que se describe en TAREA-A.md. Primero escribe un test que lo reproduzca y comprueba que falla.
- **Qué propuso el agente:** clasificó el trabajo como pequeño, no creó ningún documento, escribió un test que falló por la razón esperada y luego cambió una línea.
- **Decisión:** aceptado. Por qué: el test reproduce exactamente los pasos del reporte y el cambio es mínimo.
- **Cómo lo verifiqué:** `python -m pytest` con todos los tests en verde, y repetí los pasos del reporte en el navegador.

## Entradas

### Entrada 1

- **Fecha:** 2026-12-05
- **Paso del laboratorio:** Tarea A (ODD)
- **Prompt clave (literal):**
  > Corrige el bug que se describe en @TAREA-A.md y haz un commit con el cambio.
- **Qué propuso el agente:** clasificó el trabajo como pequeño y no creó ningún documento (nada en `odd/`). Encontró la causa: `limpiar_hechas()` hacía `remove()` sobre la misma lista que recorría, así que se saltaba la tarea siguiente a cada borrado. Escribió primero `test_limpiar_hechas_quita_las_hechas_seguidas` (RED: `1 failed, 24 passed`), cambió una línea para recorrer una copia (`for tarea in list(tareas):`) y quedó en verde (`25 passed`). Hizo un solo commit: `03c3332 fix: Limpiar hechas quita todas las tareas hechas`. Intentó guardar lo aprendido en su memoria (Engram) y no pudo; eso no afectó al cambio.
- **Decisión:** aceptado. Por qué: el test reproduce el caso del reporte (dos hechas seguidas), falla por la razón esperada antes del fix y el cambio es mínimo.
- **Cómo lo verifiqué:** `python -m pytest` con 25 en verde; ejecuté el test nuevo contra el `tareas.py` anterior al commit y falló (RED confirmado); revisé `git log --stat` (solo `tareas.py` y `test_tareas.py`, un commit `fix:`, ningún documento); repetí los pasos de `TAREA-A.md` en el navegador y el resultado fue el esperado.

### Entrada 2

- **Fecha:** 2026-12-05
- **Paso del laboratorio:** Tarea B (ODD)
- **Prompt clave (literal):**
  > Implementa la feature que desribe @TAREA-B.md. Los criterios 1 a 10 y 17 son obligatorios; los de las vista web (11 a 16) son opcionales: hazlos solo si terminas los obligatorios.
- **Qué propuso el agente:** clasificó la tarea como **sustancial** y creó `odd/tasks/prioridad-tareas.md` (Specs S1-S17, Tasks T1-T7 y Log) antes de escribir código; el `Log` empieza con mi pedido literal (L1) y cada tarea apunta a sus specs. Trabajó en siete unidades con test primero (RED registrado en el Log de cada una): prioridad en `agregar`, `cambiar_prioridad`, `ordenar_por_prioridad`, `filtrar_por_prioridad`, compatibilidad de `almacen.cargar`, vista web (opcional) y cierre. Hizo 6 commits `feat:` y 1 `docs:`. No creó nada en `sdd/`. Engram volvió a fallar al guardar (L3 del Log).
- **Cambio de requisito (no un test ajustado para que pase):** el criterio 3 cambia lo que devuelve `agregar`, que ahora incluye `"prioridad": "media"`. Por eso `test_agregar_devuelve_la_tarea_y_la_pone_al_final` se actualizó para esperar la clave nueva. El resto de los tests que ya venían no cambió.
- **Corrección al agente:** en el commit de cierre (`73f99a4`) el agente escribió esta entrada por su cuenta, con "Decisión: aceptado" y su propia verificación por HTTP, y además incluyó en ese commit mi Entrada 1, que yo aún no había guardado. La bitácora y la verificación me corresponden a mí, así que reescribí esta entrada con mi decisión y mis comprobaciones.
- **Decisión:** aceptado. Por qué: cada criterio obligatorio (1-10) tiene su spec y al menos un test, los mensajes de error son los exactos, hay un commit por unidad y la vista web se hizo después de tener los obligatorios en verde.
- **Cómo lo verifiqué:** `python -m pytest` con `44 passed`; revisé `git log --stat` (un commit por unidad y el documento en `odd/`) y el documento ODD (Log con el pedido literal, cada tarea con su spec); leí el cambio en `tareas.py` y `almacen.py`. En el navegador, con el servidor reiniciado y un `tareas.json` antiguo sin prioridad: las tareas aparecen como `media`, creé tareas con prioridad, cambié la prioridad de una tarea, la lista se ve ordenada alta → media → baja, los filtros Todas/Alta/Media/Baja funcionan y `/?prioridad=urgente` muestra el aviso rojo con todas las tareas.

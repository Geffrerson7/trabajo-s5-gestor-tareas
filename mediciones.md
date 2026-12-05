# Mediciones del laboratorio

Completa una fila por tarea. Mide desde tu primer prompt hasta tener todos los tests en verde y el último commit hecho.

| Tarea | Método | Minutos | Tokens | Archivos de documentación creados | Tests en verde | Commits | ¿El agente clasificó bien? |
|---|---|---|---|---|---|---|---|
| A (bug) | ODD | 2 (2m 5s) | no visible (DeepSeek V4.1 Flash Free, 78.2 tok/s) | 0 | sí, 25 | 1 | sí: pequeño, sin documento, test primero y un solo commit `fix:` |
| B (prioridad) | ODD | 8 (8m 6s) | no visible (DeepSeek V4.1 Flash Free, 89.2 tok/s) | 1 (`odd/tasks/prioridad-tareas.md`) | sí, 44 | 7 (6 `feat:` + 1 `docs:`) | sí: sustancial, con documento antes del código, test primero y un commit por unidad. Pero escribió por su cuenta la entrada de `ai-log.md` |

Cómo llenar cada columna:

- **Método:** `ODD` o `SDD`. Si usaste el Plan B, agrega `(Plan B)`.
- **Tokens:** los que muestre OpenCode al terminar la tarea. Con un modelo gratuito el costo aparece en $0, por eso se anotan tokens y no costo. Si OpenCode no muestra tokens, escribe `no visible`.
- **Archivos de documentación creados:** los `.md` nuevos que dejó la tarea, por ejemplo `odd/tasks/prioridad-tareas.md` o `sdd/spec.md`. Si no hubo ninguno, escribe `0`. Revísalo con `git log --stat`.
- **Tests en verde:** `sí` o `no`, más la cantidad que muestra `python -m pytest`. Ejemplo: `sí, 25`.
- **Commits:** cuántos commits hizo la tarea. Revísalo con `git log --oneline`.
- **¿El agente clasificó bien?:** en la Tarea A lo correcto es "pequeño, sin documento"; en la Tarea B con ODD, "sustancial, con documento". Escribe `sí` o `no` y qué hizo. En la Tarea B con SDD escribe si respetó el flujo SDD o si creó otros documentos.

## Reflexión

Responde en dos o tres líneas cada una:

1. ¿Cuándo elegirías SDD en lugar de ODD?

   Cuando el pedido no trae detalles fáciles de pasar por alto, como el texto vacío como prioridad inválida (criterio 2), no agregar nada si la prioridad es inválida (4), mantener el orden entre iguales (7), contar como `media` una tarea sin prioridad (9) o el cambio de requisito en el test de `agregar`: SDD obliga a revisarlos antes de escribir código.
   En la Tarea B ya venían escritos en `TAREA-B.md` y ODD los cubrió todos con tests, así que ahí SDD habría repetido la especificación.

2. Si la sesión se hubiera cortado a la mitad de la Tarea B, ¿qué te habría servido más para retomarla: los documentos, el historial de Git o la memoria del agente? ¿Por qué?

   El documento ODD y Git bastan para retomar: las tareas del documento muestran qué unidad sigue, el Log muestra qué ha estado haciendo el agente y Git muestra exactamente qué código quedó guardado en cada commit. La memoria del agente no es confiable: Engram falló en las dos tareas.

3. ¿En qué momento tuviste que corregir al agente y qué habría pasado si no lo hubieras hecho?

   En la Tarea B, el agente escribió por su cuenta mi entrada de `ai-log.md` (commit `73f99a4`), con "Decisión: aceptado" y su propia verificación por HTTP, y además guardó en ese commit mi Entrada 1. La reescribí con mi decisión y mis comprobaciones (pytest, `git log --stat` y el navegador).
   Si no lo hubiera hecho, la bitácora diría que yo verifiqué algo que solo probó el agente.

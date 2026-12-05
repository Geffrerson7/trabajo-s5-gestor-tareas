# Prioridad de las tareas

Feature: prioridad-tareas · Estado: completada · Rama: main · Estrategia: commits por unidad de trabajo · Runner: `python -m pytest`

## Specs

- **S1** Prioridades válidas: `alta`, `media` y `baja`. Se aceptan con mayúsculas y con espacios en los extremos, y se guardan en minúsculas: `"  Alta "` se guarda como `"alta"`.
- **S2** Cualquier otro valor lanza `ValueError("La prioridad debe ser alta, media o baja")`. Esto incluye el texto vacío.
- **S3** `agregar(tareas, titulo, prioridad="media")` guarda la prioridad en la tarea nueva. Sin prioridad, la tarea queda en `media`: `agregar([], "Leer")` devuelve `{"id": 1, "titulo": "Leer", "hecha": False, "prioridad": "media"}`.
- **S4** `agregar` con una prioridad no válida lanza el error de S2 y no agrega nada a la lista. Las reglas del título no cambian.
- **S5** `cambiar_prioridad(tareas, id_tarea, prioridad)` cambia la prioridad de la tarea y la devuelve. No cambia su id, su título ni si está hecha.
- **S6** `cambiar_prioridad` con un id que no existe lanza `ValueError("No existe la tarea 7")` (con el id que se pidió). Con una prioridad no válida lanza el error de S2 y la tarea no cambia.
- **S7** `ordenar_por_prioridad(tareas)` devuelve una lista nueva con las tareas en este orden: primero `alta`, luego `media` y al final `baja`. Las tareas con la misma prioridad mantienen el orden que tenían. La lista recibida no cambia.
- **S8** `filtrar_por_prioridad(tareas, prioridad)` devuelve una lista nueva solo con las tareas de esa prioridad, en el mismo orden. La prioridad pedida sigue S1, y una prioridad no válida lanza el error de S2. La lista recibida no cambia.
- **S9** En `ordenar_por_prioridad` y `filtrar_por_prioridad`, una tarea que no tiene la clave `prioridad` cuenta como `media`.
- **S10** `almacen.cargar()` lee sin errores un `tareas.json` creado antes de esta feature, es decir, sin la clave `prioridad`. Cada tarea sin esa clave se devuelve con `"prioridad": "media"`; las que ya la tienen la conservan.
- **S11** Cada tarea muestra su prioridad. *(opcional)*
- **S12** El formulario de tarea nueva permite elegir la prioridad; si no se elige, es `media`. *(opcional)*
- **S13** Cada tarea permite cambiar su prioridad. *(opcional)*
- **S14** La lista se muestra ordenada por prioridad, como en S7. En `tareas.json` las tareas siguen guardadas en el orden en que se agregaron. *(opcional)*
- **S15** Hay enlaces para filtrar: Todas, Alta, Media y Baja. El filtro usa la dirección `/?prioridad=alta` (o `media`, o `baja`). Si la dirección trae una prioridad no válida, por ejemplo `/?prioridad=urgente`, la página muestra el aviso rojo `La prioridad debe ser alta, media o baja` y todas las tareas. *(opcional)*
- **S16** Con un `tareas.json` antiguo, la página abre sin errores y muestra esas tareas con prioridad `media`. *(opcional)*
- **S17** Cada criterio del 1 al 10 tiene al menos un test, y `python -m pytest` termina con todos los tests en verde.

## Tasks

- [x] T1 · S1-S4 · Validar prioridad y aceptarla en `agregar` (más actualizar el test de S3) · inline · commit: `feat: Agregar prioridad a las tareas nuevas`
- [x] T2 · S5-S6 · Implementar `cambiar_prioridad` · inline · commit: `feat: Cambiar la prioridad de una tarea`
- [x] T3 · S7, S9 · Implementar `ordenar_por_prioridad` · inline · commit: `feat: Ordenar tareas por prioridad`
- [x] T4 · S8, S9 · Implementar `filtrar_por_prioridad` · inline · commit: `feat: Filtrar tareas por prioridad`
- [x] T5 · S10 · Normalizar prioridad al cargar `tareas.json` antiguo · inline · commit: `feat: Cargar tareas antiguas con prioridad media`
- [x] T6 · S11-S16 *(opcional)* · Vista web: mostrar, elegir, cambiar, ordenar y filtrar · inline · commit: `feat: Prioridad en la vista web`
- [x] T7 · S17 · Suite completa en verde, nota de S3 en `ai-log.md` · inline · commit: `docs: Cerrar la feature de prioridad`

Riesgo por unidad: ninguna toca datos irrecuperables ni rompe contratos existentes (S3 añade un parámetro opcional y S10 solo normaliza al leer, con tests). `Risk: none` en T1-T5; T6 es UI sin efecto persistente nuevo.

## Log

- **L1** Pedido original, literal: "Implementa la feature que desribe @TAREA-B.md. Los criterios 1 a 10 y 17 son obligatorios; los de las vista web (11 a 16) son opcionales: hazlos solo si terminas los obligatorios."
- **L2** Clasificado como sustancial: 17 criterios, tres funciones nuevas, cambio de firma de `agregar`, compatibilidad de formato persistido y vista web opcional. Se crea este documento antes de escribir código, sin documentos en `sdd/`.
- **L3** Espejo en Engram pendiente: el servidor respondió degradado y `mem_save` no pudo resolver sesión autoritativa. Se conserva el documento local.
- **L4** T1 (S1-S4): RED `4 failed, 24 passed` (falta el parámetro y la clave `prioridad` en el dict de S3); GREEN `28 passed`. Commit `a139728 feat: Agregar prioridad a las tareas nuevas`.
- **L5** T2 (S5-S6): RED `ImportError: cannot import name 'cambiar_prioridad'`; GREEN `33 passed`. Commit `4ee21f1 feat: Cambiar la prioridad de una tarea`.
- **L6** T3 (S7, S9): RED `ImportError: cannot import name 'ordenar_por_prioridad'`; GREEN `37 passed`. Commit `edb2f94 feat: Ordenar tareas por prioridad`.
- **L7** T4 (S8, S9): RED `ImportError: cannot import name 'filtrar_por_prioridad'`; GREEN `42 passed`. Commit `fa7c208 feat: Filtrar tareas por prioridad`.
- **L8** T5 (S10): RED `1 failed, 43 passed` (el archivo antiguo se leía sin `prioridad`); GREEN `44 passed`. Commit `0ed227a feat: Cargar tareas antiguas con prioridad media`.
- **L9** T6 (S11-S16): verificado por HTTP en una copia temporal con `tareas.json` antiguo: la página abre con prioridad `media`, el formulario permite alta/media/baja, cambiar prioridad funciona, la lista se muestra ordenada, `tareas.json` conserva el orden de alta, los filtros `/?prioridad=` funcionan y `/?prioridad=urgente` muestra el aviso rojo exacto con todas las tareas. Commit `9beffb7 feat: Prioridad en la vista web`.
- **L10** T7 (S17): mapa criterio→test revisado (1-10 con al menos un test cada uno) y `python -m pytest` con `44 passed`. Nota de cambio de requisito de S3 anotada en `ai-log.md`.

"""Tests de tareas.py. Ejecútalos con: python -m pytest

Un test por cada regla del docstring de cada función.
"""

import pytest

import almacen
from tareas import (
    agregar,
    cambiar_prioridad,
    completar,
    editar,
    eliminar,
    filtrar_por_prioridad,
    limpiar_hechas,
    ordenar_por_prioridad,
)


def tareas_de_ejemplo():
    """Devuelve una lista nueva de tres tareas para cada test."""
    return [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 2, "titulo": "Leer", "hecha": True},
        {"id": 3, "titulo": "Practicar", "hecha": False},
    ]


# agregar


def test_agregar_devuelve_la_tarea_y_la_pone_al_final():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": False}]
    tarea = agregar(tareas, "Leer")
    assert tarea == {"id": 2, "titulo": "Leer", "hecha": False, "prioridad": "media"}
    assert tareas[-1] == tarea
    assert len(tareas) == 2


def test_agregar_acepta_la_prioridad_y_la_guarda_en_minusculas():
    tareas = []
    tarea = agregar(tareas, "Leer", "  Alta ")
    assert tarea["prioridad"] == "alta"
    assert tareas[0]["prioridad"] == "alta"


def test_agregar_prioridad_no_valida_da_error_y_no_agrega():
    tareas = []
    with pytest.raises(ValueError, match="La prioridad debe ser alta, media o baja"):
        agregar(tareas, "Leer", "urgente")
    assert tareas == []


def test_agregar_prioridad_vacia_da_error_y_no_agrega():
    tareas = []
    with pytest.raises(ValueError, match="La prioridad debe ser alta, media o baja"):
        agregar(tareas, "Leer", "   ")
    assert tareas == []


def test_agregar_quita_los_espacios_de_los_extremos():
    tareas = []
    tarea = agregar(tareas, "   Estudiar para el parcial  ")
    assert tarea["titulo"] == "Estudiar para el parcial"


def test_agregar_titulo_vacio_da_error():
    tareas = []
    with pytest.raises(ValueError, match="El título no puede estar vacío"):
        agregar(tareas, "    ")
    assert tareas == []


def test_agregar_acepta_un_titulo_de_80_caracteres():
    tareas = []
    tarea = agregar(tareas, "a" * 80)
    assert tarea["titulo"] == "a" * 80


def test_agregar_titulo_de_81_caracteres_da_error():
    tareas = []
    with pytest.raises(ValueError, match="El título no puede superar 80 caracteres"):
        agregar(tareas, "a" * 81)
    assert tareas == []


def test_agregar_en_lista_vacia_usa_el_id_1():
    tareas = []
    tarea = agregar(tareas, "Estudiar")
    assert tarea["id"] == 1


def test_agregar_usa_el_id_mas_alto_mas_uno():
    # Las tareas 2, 3 y 4 se eliminaron: el id nuevo no debe repetir ninguno.
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 5, "titulo": "Leer", "hecha": False},
    ]
    tarea = agregar(tareas, "Practicar")
    assert tarea["id"] == 6


def test_agregar_la_tarea_nueva_empieza_sin_hacer():
    tareas = [{"id": 1, "titulo": "Estudiar", "hecha": True}]
    tarea = agregar(tareas, "Leer")
    assert tarea["hecha"] is False


# completar


def test_completar_marca_la_tarea_como_hecha_y_la_devuelve():
    tareas = tareas_de_ejemplo()
    tarea = completar(tareas, 1)
    assert tarea == {"id": 1, "titulo": "Estudiar", "hecha": True}
    assert tareas[0]["hecha"] is True


def test_completar_id_inexistente_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="No existe la tarea 99"):
        completar(tareas, 99)
    assert tareas == tareas_de_ejemplo()


def test_completar_dos_veces_la_tarea_sigue_hecha():
    tareas = tareas_de_ejemplo()
    completar(tareas, 1)
    tarea = completar(tareas, 1)
    assert tarea["hecha"] is True


# eliminar


def test_eliminar_quita_la_tarea_y_la_devuelve():
    tareas = tareas_de_ejemplo()
    tarea = eliminar(tareas, 2)
    assert tarea == {"id": 2, "titulo": "Leer", "hecha": True}
    assert tarea not in tareas
    assert len(tareas) == 2


def test_eliminar_id_inexistente_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="No existe la tarea 99"):
        eliminar(tareas, 99)
    assert tareas == tareas_de_ejemplo()


def test_eliminar_no_cambia_los_ids_de_las_demas():
    tareas = tareas_de_ejemplo()
    eliminar(tareas, 2)
    assert [tarea["id"] for tarea in tareas] == [1, 3]


# editar


def test_editar_cambia_el_titulo_y_devuelve_la_tarea():
    tareas = tareas_de_ejemplo()
    tarea = editar(tareas, 1, "Estudiar para el parcial")
    assert tarea == {"id": 1, "titulo": "Estudiar para el parcial", "hecha": False}
    assert tareas[0]["titulo"] == "Estudiar para el parcial"


def test_editar_quita_los_espacios_de_los_extremos():
    tareas = tareas_de_ejemplo()
    tarea = editar(tareas, 1, "  Repasar  ")
    assert tarea["titulo"] == "Repasar"


def test_editar_titulo_vacio_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="El título no puede estar vacío"):
        editar(tareas, 1, "   ")
    assert tareas[0]["titulo"] == "Estudiar"


def test_editar_acepta_un_titulo_de_80_caracteres():
    tareas = tareas_de_ejemplo()
    tarea = editar(tareas, 1, "a" * 80)
    assert tarea["titulo"] == "a" * 80


def test_editar_titulo_de_81_caracteres_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="El título no puede superar 80 caracteres"):
        editar(tareas, 1, "a" * 81)
    assert tareas[0]["titulo"] == "Estudiar"


def test_editar_id_inexistente_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="No existe la tarea 99"):
        editar(tareas, 99, "Repasar")
    assert tareas == tareas_de_ejemplo()


def test_editar_no_cambia_si_la_tarea_esta_hecha():
    tareas = tareas_de_ejemplo()
    hecha = editar(tareas, 2, "Leer el capítulo 3")
    pendiente = editar(tareas, 1, "Repasar")
    assert hecha["hecha"] is True
    assert pendiente["hecha"] is False


# cambiar_prioridad


def test_cambiar_prioridad_cambia_la_prioridad_y_devuelve_la_tarea():
    tareas = tareas_de_ejemplo()
    tarea = cambiar_prioridad(tareas, 1, "alta")
    assert tarea["prioridad"] == "alta"
    assert tareas[0]["prioridad"] == "alta"


def test_cambiar_prioridad_no_cambia_id_titulo_ni_hecha():
    tareas = tareas_de_ejemplo()
    tarea = cambiar_prioridad(tareas, 2, "baja")
    assert (tarea["id"], tarea["titulo"], tarea["hecha"]) == (2, "Leer", True)


def test_cambiar_prioridad_normaliza_mayusculas_y_espacios():
    tareas = tareas_de_ejemplo()
    tarea = cambiar_prioridad(tareas, 1, " Baja ")
    assert tarea["prioridad"] == "baja"


def test_cambiar_prioridad_id_inexistente_da_error():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="No existe la tarea 99"):
        cambiar_prioridad(tareas, 99, "alta")
    assert tareas == tareas_de_ejemplo()


def test_cambiar_prioridad_no_valida_da_error_y_no_cambia():
    tareas = tareas_de_ejemplo()
    with pytest.raises(ValueError, match="La prioridad debe ser alta, media o baja"):
        cambiar_prioridad(tareas, 1, "urgente")
    assert tareas == tareas_de_ejemplo()


# ordenar_por_prioridad


def test_ordenar_por_prioridad_pone_alta_media_baja():
    tareas = [
        {"id": 1, "titulo": "Baja", "hecha": False, "prioridad": "baja"},
        {"id": 2, "titulo": "Media", "hecha": False, "prioridad": "media"},
        {"id": 3, "titulo": "Alta", "hecha": False, "prioridad": "alta"},
    ]
    ordenadas = ordenar_por_prioridad(tareas)
    assert [tarea["id"] for tarea in ordenadas] == [3, 2, 1]


def test_ordenar_por_prioridad_mantiene_el_orden_entre_iguales():
    tareas = [
        {"id": 1, "titulo": "Alta 1", "hecha": False, "prioridad": "alta"},
        {"id": 2, "titulo": "Media 1", "hecha": False, "prioridad": "media"},
        {"id": 3, "titulo": "Alta 2", "hecha": False, "prioridad": "alta"},
        {"id": 4, "titulo": "Baja 1", "hecha": False, "prioridad": "baja"},
        {"id": 5, "titulo": "Media 2", "hecha": False, "prioridad": "media"},
    ]
    ordenadas = ordenar_por_prioridad(tareas)
    assert [tarea["id"] for tarea in ordenadas] == [1, 3, 2, 5, 4]


def test_ordenar_por_prioridad_no_cambia_la_lista_recibida():
    tareas = [
        {"id": 1, "titulo": "Baja", "hecha": False, "prioridad": "baja"},
        {"id": 2, "titulo": "Alta", "hecha": False, "prioridad": "alta"},
    ]
    ordenadas = ordenar_por_prioridad(tareas)
    assert [tarea["id"] for tarea in tareas] == [1, 2]
    assert ordenadas is not tareas


def test_ordenar_por_prioridad_sin_clave_cuenta_como_media():
    tareas = [
        {"id": 1, "titulo": "Baja", "hecha": False, "prioridad": "baja"},
        {"id": 2, "titulo": "Vieja", "hecha": False},
        {"id": 3, "titulo": "Alta", "hecha": False, "prioridad": "alta"},
    ]
    ordenadas = ordenar_por_prioridad(tareas)
    assert [tarea["id"] for tarea in ordenadas] == [3, 2, 1]


# filtrar_por_prioridad


def test_filtrar_por_prioridad_devuelve_solo_las_de_esa_prioridad():
    tareas = [
        {"id": 1, "titulo": "Alta 1", "hecha": False, "prioridad": "alta"},
        {"id": 2, "titulo": "Media", "hecha": False, "prioridad": "media"},
        {"id": 3, "titulo": "Baja", "hecha": False, "prioridad": "baja"},
        {"id": 4, "titulo": "Alta 2", "hecha": False, "prioridad": "alta"},
    ]
    filtradas = filtrar_por_prioridad(tareas, "alta")
    assert [tarea["id"] for tarea in filtradas] == [1, 4]


def test_filtrar_por_prioridad_normaliza_mayusculas_y_espacios():
    tareas = [
        {"id": 1, "titulo": "Alta", "hecha": False, "prioridad": "alta"},
        {"id": 2, "titulo": "Baja", "hecha": False, "prioridad": "baja"},
    ]
    filtradas = filtrar_por_prioridad(tareas, "  Baja ")
    assert [tarea["id"] for tarea in filtradas] == [2]


def test_filtrar_por_prioridad_no_valida_da_error():
    tareas = [{"id": 1, "titulo": "Alta", "hecha": False, "prioridad": "alta"}]
    with pytest.raises(ValueError, match="La prioridad debe ser alta, media o baja"):
        filtrar_por_prioridad(tareas, "urgente")


def test_filtrar_por_prioridad_no_cambia_la_lista_recibida():
    tareas = [
        {"id": 1, "titulo": "Alta", "hecha": False, "prioridad": "alta"},
        {"id": 2, "titulo": "Baja", "hecha": False, "prioridad": "baja"},
    ]
    filtradas = filtrar_por_prioridad(tareas, "alta")
    assert [tarea["id"] for tarea in tareas] == [1, 2]
    assert filtradas is not tareas


def test_filtrar_por_prioridad_sin_clave_cuenta_como_media():
    tareas = [
        {"id": 1, "titulo": "Alta", "hecha": False, "prioridad": "alta"},
        {"id": 2, "titulo": "Vieja", "hecha": False},
        {"id": 3, "titulo": "Media", "hecha": False, "prioridad": "media"},
    ]
    filtradas = filtrar_por_prioridad(tareas, "media")
    assert [tarea["id"] for tarea in filtradas] == [2, 3]


# limpiar_hechas


def test_limpiar_hechas_quita_las_hechas_y_las_devuelve():
    tareas = tareas_de_ejemplo()
    quitadas = limpiar_hechas(tareas)
    assert quitadas == [{"id": 2, "titulo": "Leer", "hecha": True}]
    assert [tarea["id"] for tarea in tareas] == [1, 3]


def test_limpiar_hechas_quita_las_hechas_seguidas():
    # Bug reportado: con dos hechas seguidas, la segunda se quedaba en la lista.
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": True},
        {"id": 2, "titulo": "Leer", "hecha": True},
        {"id": 3, "titulo": "Practicar", "hecha": False},
    ]
    quitadas = limpiar_hechas(tareas)
    assert [tarea["id"] for tarea in quitadas] == [1, 2]
    assert [tarea["id"] for tarea in tareas] == [3]


def test_limpiar_hechas_sin_hechas_no_cambia_nada():
    tareas = [
        {"id": 1, "titulo": "Estudiar", "hecha": False},
        {"id": 2, "titulo": "Leer", "hecha": False},
    ]
    quitadas = limpiar_hechas(tareas)
    assert quitadas == []
    assert [tarea["id"] for tarea in tareas] == [1, 2]


def test_limpiar_hechas_en_lista_vacia_devuelve_lista_vacia():
    tareas = []
    assert limpiar_hechas(tareas) == []
    assert tareas == []


# almacen.cargar


def test_cargar_agrega_prioridad_media_a_las_tareas_sin_prioridad(tmp_path):
    ruta = tmp_path / "tareas.json"
    ruta.write_text(
        '[{"id": 1, "titulo": "Vieja", "hecha": false}]', encoding="utf-8"
    )
    tareas = almacen.cargar(ruta)
    assert tareas == [
        {"id": 1, "titulo": "Vieja", "hecha": False, "prioridad": "media"}
    ]


def test_cargar_conserva_la_prioridad_que_ya_tiene_la_tarea(tmp_path):
    ruta = tmp_path / "tareas.json"
    ruta.write_text(
        '[{"id": 1, "titulo": "Nueva", "hecha": false, "prioridad": "alta"}]',
        encoding="utf-8",
    )
    tareas = almacen.cargar(ruta)
    assert tareas[0]["prioridad"] == "alta"

"""Tests de prestamos.py. Ejecútalos con: python -m pytest

Estos tests de prestar() y dias_de_atraso() son el modelo: un test por cada
regla del docstring. Escribe los de devolver(), calcular_multa() y renovar()
con el mismo estilo, antes de implementar cada función.
"""

from datetime import date

import pytest

from prestamos import calcular_multa, devolver, dias_de_atraso, prestar, renovar

HOY = date(2026, 11, 2)


def prestamo(id_, libro_id, usuario, devuelto=None):
    """Arma un préstamo de ejemplo para los tests."""
    return {
        "id": id_,
        "libro_id": libro_id,
        "usuario": usuario,
        "fecha_prestamo": date(2026, 10, 20),
        "fecha_limite": date(2026, 11, 3),
        "devuelto": devuelto,
        "renovado": False,
    }


def test_prestar_devuelve_el_prestamo_y_lo_pone_al_final():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]
    nuevo = prestar(prestamos, "L2", "Carlos Huamán", HOY)
    assert nuevo == {
        "id": 2,
        "libro_id": "L2",
        "usuario": "Carlos Huamán",
        "fecha_prestamo": HOY,
        "fecha_limite": date(2026, 11, 16),
        "devuelto": None,
        "renovado": False,
    }
    assert prestamos[-1] == nuevo
    assert len(prestamos) == 2


def test_prestar_quita_los_espacios_del_usuario():
    prestamos = []
    nuevo = prestar(prestamos, "L1", "   Ana Quispe  ", HOY)
    assert nuevo["usuario"] == "Ana Quispe"


def test_prestar_usuario_vacio_da_error():
    prestamos = []
    with pytest.raises(ValueError, match="El usuario no puede estar vacío"):
        prestar(prestamos, "L1", "    ", HOY)
    assert prestamos == []


def test_prestar_libro_ya_prestado_da_error():
    prestamos = [prestamo(1, "L7", "Ana Quispe")]
    with pytest.raises(ValueError, match="El libro L7 ya está prestado"):
        prestar(prestamos, "L7", "Carlos Huamán", HOY)
    assert len(prestamos) == 1


def test_prestar_un_libro_devuelto_se_puede_volver_a_prestar():
    prestamos = [prestamo(1, "L7", "Ana Quispe", devuelto=date(2026, 11, 1))]
    nuevo = prestar(prestamos, "L7", "Carlos Huamán", HOY)
    assert nuevo["id"] == 2


def test_prestar_usuario_con_3_prestamos_activos_da_error():
    prestamos = [
        prestamo(1, "L1", "Ana Quispe"),
        prestamo(2, "L2", "Ana Quispe"),
        prestamo(3, "L3", "Ana Quispe"),
    ]
    with pytest.raises(ValueError, match="El usuario ya tiene 3 préstamos activos"):
        prestar(prestamos, "L4", "Ana Quispe", HOY)
    assert len(prestamos) == 3


def test_prestar_en_lista_vacia_usa_el_id_1():
    prestamos = []
    nuevo = prestar(prestamos, "L1", "Ana Quispe", HOY)
    assert nuevo["id"] == 1


def test_prestar_usa_el_id_mas_alto_mas_uno():
    # Los préstamos 2, 3 y 4 se borraron del registro: el id nuevo no debe repetir ninguno.
    prestamos = [
        prestamo(1, "L1", "Ana Quispe"),
        prestamo(5, "L5", "Carlos Huamán"),
    ]
    nuevo = prestar(prestamos, "L9", "Rosa Condori", HOY)
    assert nuevo["id"] == 6


def test_dias_de_atraso_devuelto_un_dia_antes_es_0():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 9)) == 0


def test_dias_de_atraso_devuelto_una_semana_antes_es_0():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 3)) == 0


def test_devolver_guarda_la_fecha_y_retorna_el_prestamo():
    otro = prestamo(1, "L1", "Ana Quispe")
    seleccionado = prestamo(7, "L7", "Carlos Huamán")
    prestamos = [otro, seleccionado]
    fecha = date(2026, 11, 4)

    resultado = devolver(prestamos, 7, fecha)

    assert resultado is seleccionado
    assert seleccionado["devuelto"] == fecha
    assert otro["devuelto"] is None
    assert prestamos == [otro, seleccionado]


def test_devolver_id_inexistente_da_error():
    prestamos = [prestamo(1, "L1", "Ana Quispe")]

    with pytest.raises(ValueError, match="^No existe el préstamo 7$"):
        devolver(prestamos, 7, date(2026, 11, 4))

    assert prestamos[0]["devuelto"] is None


def test_devolver_dos_veces_conserva_la_primera_fecha():
    primera_fecha = date(2026, 11, 3)
    prestamos = [prestamo(7, "L7", "Ana Quispe", devuelto=primera_fecha)]

    with pytest.raises(ValueError, match="^El préstamo 7 ya fue devuelto$"):
        devolver(prestamos, 7, date(2026, 11, 4))

    assert prestamos[0]["devuelto"] == primera_fecha


def test_dias_de_atraso_devuelto_en_la_fecha_limite_es_0():
    limite = date(2026, 11, 10)
    assert dias_de_atraso(limite, limite) == 0


def test_dias_de_atraso_devuelto_al_dia_siguiente_es_1():
    assert dias_de_atraso(date(2026, 11, 10), date(2026, 11, 11)) == 1


def test_calcular_multa_prestamo_activo_da_error():
    activo = prestamo(7, "L7", "Ana Quispe")

    with pytest.raises(ValueError, match="^El préstamo 7 no ha sido devuelto$"):
        calcular_multa(activo)


@pytest.mark.parametrize(
    ("fecha_devolucion", "centimos"),
    [
        (date(2026, 11, 2), 0),
        (date(2026, 11, 3), 0),
        (date(2026, 11, 4), 50),
        (date(2026, 11, 8), 250),
        (date(2026, 11, 22), 950),
        (date(2026, 11, 23), 1000),
        (date(2026, 11, 24), 1000),
    ],
    ids=[
        "anticipada",
        "fecha-limite",
        "un-dia",
        "cinco-dias",
        "debajo-del-tope",
        "tope-exacto",
        "supera-el-tope",
    ],
)
def test_calcular_multa_en_centimos(fecha_devolucion, centimos):
    devuelto = prestamo(7, "L7", "Ana Quispe", devuelto=fecha_devolucion)

    resultado = calcular_multa(devuelto)

    assert type(resultado) is int
    assert resultado == centimos


@pytest.mark.parametrize("hoy", [date(2026, 11, 2), date(2026, 11, 3)])
def test_renovar_extiende_siete_dias_desde_el_limite(hoy):
    otro = prestamo(1, "L1", "Ana Quispe")
    seleccionado = prestamo(7, "L7", "Carlos Huamán")
    prestamos = [otro, seleccionado]

    resultado = renovar(prestamos, 7, hoy)

    assert resultado is seleccionado
    assert seleccionado["fecha_limite"] == date(2026, 11, 10)
    assert seleccionado["renovado"] is True
    assert otro["fecha_limite"] == date(2026, 11, 3)
    assert otro["renovado"] is False


def test_renovar_id_inexistente_da_error():
    with pytest.raises(ValueError, match="^No existe el préstamo 7$"):
        renovar([], 7, HOY)


def test_renovar_prestamo_devuelto_da_error():
    devuelto = prestamo(7, "L7", "Ana Quispe", devuelto=HOY)

    with pytest.raises(ValueError, match="^El préstamo 7 ya fue devuelto$"):
        renovar([devuelto], 7, HOY)

    assert devuelto["fecha_limite"] == date(2026, 11, 3)
    assert devuelto["renovado"] is False


def test_renovar_dos_veces_da_error():
    renovado = prestamo(7, "L7", "Ana Quispe")
    renovado["renovado"] = True

    with pytest.raises(ValueError, match="^El préstamo 7 ya se renovó una vez$"):
        renovar([renovado], 7, HOY)

    assert renovado["fecha_limite"] == date(2026, 11, 3)
    assert renovado["renovado"] is True


def test_renovar_prestamo_vencido_da_error():
    vencido = prestamo(7, "L7", "Ana Quispe")

    with pytest.raises(ValueError, match="^El préstamo 7 está vencido y no se puede renovar$"):
        renovar([vencido], 7, date(2026, 11, 4))

    assert vencido["fecha_limite"] == date(2026, 11, 3)
    assert vencido["renovado"] is False

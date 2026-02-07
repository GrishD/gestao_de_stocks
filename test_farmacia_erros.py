from datetime import datetime

from farmacia import Farmacia
from gestao_variantes import CodigoDuplicado
from medicamento import Medicamento


def test_codigo_duplicado():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    farmacia_dramce.cria_variante(
        codigo=9999999,
        medicamento=Medicamento(1122, "Paracetamol", "Analgésicos e Antipiréticos"),
        tamanho=20,
        dose_mg=1000,
        stock_inicial=10,
        stock_minimo=5,
    )

    try:
        farmacia_dramce.cria_variante(
            codigo=9999999,
            medicamento=Medicamento(1122, "Paracetamol", "Analgésicos e Antipiréticos"),
            tamanho=20,
            dose_mg=1000,
            stock_inicial=10,
            stock_minimo=5,
        )
        raise AssertionError("criação com código duplicado deveria falhar")
    except CodigoDuplicado:
        pass

    assert len(farmacia_dramce.variantes) == 1


test_codigo_duplicado()
print("✅")

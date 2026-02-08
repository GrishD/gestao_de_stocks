from datetime import datetime

from farmacia import Farmacia
from gestao_medicamentos import CodigoDuplicado
from gestao_medicamentos import CodigoInexistente


def test_criar_medicamento_codigo_duplicado():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    farmacia_dramce.cria_medicamento(
        codigo=9999999,
        nome="Paracetamol",
        tamanho=20,
        dose_mg=1000,
        stock_inicial=10,
        stock_minimo=5,
    )

    try:
        farmacia_dramce.cria_medicamento(
            codigo=9999999,
            nome="Paracetamol",
            tamanho=20,
            dose_mg=1000,
            stock_inicial=10,
            stock_minimo=5,
        )
        raise AssertionError("criação com código duplicado deveria falhar")
    except CodigoDuplicado:
        pass

    assert len(farmacia_dramce.medicamentos) == 1


def test_vender_medicamento_inexistente():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    try:
        farmacia_dramce.vende_stock(
            codigo=123,
            quantidade=5,
            codigo_cliente=4,
        )
        raise AssertionError("Medicamento inexistente")
    except CodigoInexistente:
        pass


test_criar_medicamento_codigo_duplicado()
test_vender_medicamento_inexistente()
print("✅")

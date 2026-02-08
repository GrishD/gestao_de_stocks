from datetime import datetime

from farmacia import Farmacia
from gestao_medicamentos import CodigoDuplicado
from gestao_medicamentos import MedicamentoInexistente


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
    except MedicamentoInexistente:
        pass

def test_rececionar_medicamento_inexistente():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    try:
        farmacia_dramce.receciona_stock(
            codigo=123,
            quantidade=5,
            codigo_fornecedor=30,
        )
        raise AssertionError("Medicamento inexistente")
    except MedicamentoInexistente:
        pass

def test_ajustar_stock_medicamento_inexistente():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    try:
        farmacia_dramce.ajusta_stock(
            codigo=123,
            quantidade=5,
            motivo= "roubo",
        )
        raise AssertionError("Medicamento inexistente")
    except MedicamentoInexistente:
        pass

def test_devolver_stock_medicamento_inexistente():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    try:
        farmacia_dramce.devolve_stock_fornecedor(
            codigo=123,
            quantidade=5,
            codigo_fornecedor= 5,
        )
        raise AssertionError("Medicamento inexistente")
    except MedicamentoInexistente:
        pass

def test_devolver_venda_medicamento_inexistente():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    try:
        farmacia_dramce.devolve_venda_cliente(
            codigo=123,
            quantidade=5,
            codigo_cliente=4,
        )
        raise AssertionError("Medicamento inexistente")
    except MedicamentoInexistente:
        pass

test_criar_medicamento_codigo_duplicado()
test_vender_medicamento_inexistente()
test_rececionar_medicamento_inexistente()
test_ajustar_stock_medicamento_inexistente()
test_devolver_stock_medicamento_inexistente()
test_devolver_venda_medicamento_inexistente()
print("✅")

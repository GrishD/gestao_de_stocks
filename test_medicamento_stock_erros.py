from datetime import datetime

from model.cliente import Cliente
from model.fornecedor import Fornecedor
from model.medicamento import (
    MedicamentoStock, StockInicialNegativo,
)
from model.movimento import (
    Venda,
    Ajuste,
    Compra,
    EntradaNegativa,
    SaidaNegativa,
    AjusteNegativo,
)


def test_criacao_stock_negativo():
    try:
        MedicamentoStock(
            codigo=111,
            dose_mg=500,
            nome= "Aspirina",
            tamanho=20,
            stock_atual=-1,
        )
        raise AssertionError("criação com stock inicial negativo devia falhar")
    except StockInicialNegativo:
        pass


def test_saida_com_quantidade_invalida():
    medicamento = MedicamentoStock(
        codigo=444,
        dose_mg=500,
        nome= "Aspirina",
        tamanho=20,
        stock_atual=5,
    )
    for descricao, valor in [("nula", 0), ("negativa", -3)]:
        try:
            medicamento.dar_saida(Venda(valor=valor, cliente=Cliente("ToZé", 2), data=datetime(2024, 1, 1, 10, 0, 0)))
            raise AssertionError(f"quantidade de saida {descricao} deveria falhar")
        except SaidaNegativa:
            pass

    assert medicamento.stock_atual == 5
    assert medicamento.movimentos == []


def test_entrada_com_quantidade_invalida():
    medicamento = MedicamentoStock(
        codigo=555,
        dose_mg=500,
        nome= "Aspirina",
        tamanho=20,
    )
    for descricao, valor in [("negativa", -10), ("zero", 0)]:
        try:
            medicamento.dar_entrada(
                Compra(valor=valor, data=datetime(2024, 1, 1, 10, 0, 0), fornecedor=Fornecedor("Plural", 1))
            )
            raise AssertionError(f"entrada {descricao} deveria falhar")
        except EntradaNegativa:
            pass

    assert medicamento.stock_atual == 0
    assert medicamento.movimentos == []


def test_ajuste_negativo():
    medicamento = MedicamentoStock(
        codigo=666,
        dose_mg=500,
        nome= "Aspirina",
        tamanho=20,
        stock_atual=5,
    )

    try:
        medicamento.ajustar(Ajuste(data=datetime(2024, 1, 1, 10, 0, 0), valor=-5, motivo="inventario"))
        raise AssertionError("ajuste para stock negativo deveria falhar")
    except AjusteNegativo:
        pass
    assert medicamento.stock_atual == 5
    assert medicamento.movimentos == []


test_criacao_stock_negativo()
test_saida_com_quantidade_invalida()
test_entrada_com_quantidade_invalida()
test_ajuste_negativo()
print("✅")

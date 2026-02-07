from datetime import datetime

from cliente import Cliente
from fornecedor import Fornecedor
from medicamento import (
    VarianteStock,
    Medicamento, StockInicialNegativo,
)
from variante_stock import (
    Venda,
    Ajuste,
    Compra,
    EntradaNegativa,
    SaidaNegativa,
    AjusteNegativo,
)


def test_criacao_stock_negativo():
    try:
        VarianteStock(
            codigo=111,
            dose_mg=500,
            medicamento=Medicamento(1234567, "Aspirina", "Analgésicos"),
            tamanho=20,
            stock_atual=-1,
        )
        raise AssertionError("criação com stock inicial negativo devia falhar")
    except StockInicialNegativo:
        pass


def test_saida_com_quantidade_invalida():
    variante = VarianteStock(
        codigo=444,
        dose_mg=500,
        medicamento=Medicamento(1234567, "Aspirina", "Analgésicos"),
        tamanho=20,
        stock_atual=5,
    )
    for descricao, valor in [("nula", 0), ("negativa", -3)]:
        try:
            variante.dar_saida(Venda(valor=valor, cliente=Cliente("ToZé", 2), data=datetime(2024, 1, 1, 10, 0, 0)))
            raise AssertionError(f"quantidade de saida {descricao} deveria falhar")
        except SaidaNegativa:
            pass

    assert variante.stock_atual == 5
    assert variante.movimentos == []


def test_entrada_com_quantidade_invalida():
    variante = VarianteStock(
        codigo=555,
        dose_mg=500,
        medicamento=Medicamento(1234567, "Aspirina", "Analgésicos"),
        tamanho=20,
    )
    for descricao, valor in [("negativa", -10), ("zero", 0)]:
        try:
            variante.dar_entrada(
                Compra(valor=valor, data=datetime(2024, 1, 1, 10, 0, 0), fornecedor=Fornecedor("Plural", 1))
            )
            raise AssertionError(f"entrada {descricao} deveria falhar")
        except EntradaNegativa:
            pass

    assert variante.stock_atual == 0
    assert variante.movimentos == []


def test_ajuste_negativo():
    variante = VarianteStock(
        codigo=666,
        dose_mg=500,
        medicamento=Medicamento(1234567,"Aspirina", "Analgésicos"),
        tamanho=20,
        stock_atual=5,
    )

    try:
        variante.ajustar(Ajuste(data=datetime(2024, 1, 1, 10, 0, 0), valor=-5, motivo="inventario"))
        raise AssertionError("ajuste para stock negativo deveria falhar")
    except AjusteNegativo:
        pass
    assert variante.stock_atual == 5
    assert variante.movimentos == []


test_criacao_stock_negativo()
test_saida_com_quantidade_invalida()
test_entrada_com_quantidade_invalida()
test_ajuste_negativo()
print("✅")

from datetime import datetime

from cliente import Cliente
from fornecedor import Fornecedor
from medicamento import VarianteStock, Medicamento


def test_variante_stock():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento("paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0),
    )

    assert variante.codigo == 1234567, "código errado"
    assert variante.dose_mg == 1000, "dose mg errada"
    assert variante.medicamento == Medicamento("paracetamol", "analgésicos e antipiréticos")
    assert variante.tamanho == 20
    assert variante.stock_minimo == 0
    assert variante.stock_atual == 0
    assert variante.em_alerta() is True  # no inicio está em alerta porque assume stock minimo = 0
    assert len(variante.movimentos) == 1
    assert variante.movimentos[0].valor == 0
    assert variante.movimentos[0].descricao() == "Movimento inicial"
    assert variante.movimentos[0].data == datetime(2024, 1, 1, 10, 0, 0)


def test_sem_alerta():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento("paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        obtem_tempo_atual=datetime.now,
    )

    assert variante.stock_minimo == 0
    assert variante.em_alerta() is False


def test_ajuste():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento("paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        obtem_tempo_atual=datetime.now,
    )

    variante.ajustar(20, "roubo")

    assert variante.stock_atual == 20
    assert variante.em_alerta() is False
    assert len(variante.movimentos) == 2
    assert variante.movimentos[1].valor == 20
    assert variante.movimentos[1].descricao() == "Ajuste: roubo"


def test_venda():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento("paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        obtem_tempo_atual=datetime.now,
    )

    variante.vender(2, cliente=Cliente("José Pedro Pinto", 1))

    assert variante.stock_atual == 38
    assert len(variante.movimentos) == 2
    assert variante.movimentos[1].valor == 2
    assert variante.movimentos[1].descricao() == "Venda"
    assert variante.movimentos[1].cliente.nome == "José Pedro Pinto"


def test_dev_fornecedor():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento("paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        stock_minimo=40,
        obtem_tempo_atual=datetime.now,
    )

    variante.devolver_fornecedor(2, fornecedor=Fornecedor("plural", 345))

    assert variante.stock_atual == 38
    assert variante.em_alerta() is True
    assert variante.movimentos[1].fornecedor.nome == "plural"


def test_venda_com_alerta():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento("paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
        obtem_tempo_atual=datetime.now,
    )

    variante.vender(10, cliente=Cliente("Pedro Luís Sousa", 2))

    assert variante.stock_atual == 30
    assert variante.em_alerta() is True
    assert variante.movimentos[1].cliente.nome == "Pedro Luís Sousa"


def test_compra():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento("paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
        obtem_tempo_atual=datetime.now,
    )

    variante.receber(10, fornecedor=Fornecedor("plural", 345))

    assert variante.stock_atual == 50
    assert variante.em_alerta() is False
    assert len(variante.movimentos) == 2
    assert variante.movimentos[1].valor == 10
    assert variante.movimentos[1].descricao() == "Compra Fornecedor"


def test_entrada_dev_cliente():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento("paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
        obtem_tempo_atual=datetime.now,
    )

    variante.devolver_por_cliente(10, cliente=Cliente("Paulo Santos", 3))

    assert variante.stock_atual == 50
    assert variante.em_alerta() is False
    assert len(variante.movimentos) == 2
    assert variante.movimentos[1].valor == 10
    assert variante.movimentos[1].descricao() == "Devolução cliente"
    assert variante.movimentos[1].cliente.nome == "Paulo Santos"


test_variante_stock()
test_sem_alerta()
test_ajuste()
test_venda()
test_dev_fornecedor()
test_venda_com_alerta()
test_compra()
test_entrada_dev_cliente()

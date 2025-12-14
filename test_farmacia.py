from datetime import datetime

from cliente import Cliente
from farmacia import Farmacia
from fornecedor import Fornecedor
from medicamento import Medicamento
from variante_stock import Ajuste, Venda


def check(valor_atual, esperado, msg=""):
    if valor_atual != esperado:
        raise AssertionError(f"❌\n\tesperado: {esperado}\n\tobtido:   {valor_atual}\n\t{msg}")


def test_criar_variante():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    assert farmacia_dramce.obtem_variante(999) is None
    check(len(farmacia_dramce.variantes), 0)

    farmacia_dramce.cria_variante(
        codigo=1234567,
        medicamento=Medicamento("Paracetamol", "Analgésicos e Antipiréticos"),
        tamanho=20,
        dose_mg=1000,
        stock_inicial=50,
        stock_minimo=45
    )

    check(len(farmacia_dramce.variantes), 1)
    paracetamol1000 = (farmacia_dramce.obtem_variante(1234567))
    assert paracetamol1000 is not None
    check(paracetamol1000.medicamento.nome, "Paracetamol")
    check(paracetamol1000.stock_atual, 50)
    check(paracetamol1000.em_alerta(), False, "paracetamol nao devia estar em alerta")
    check(len(paracetamol1000.movimentos), 1)
    check(paracetamol1000.movimentos[0].descricao(), "Ajuste: Entrada inicial")
    check(paracetamol1000.movimentos[0].data, datetime(2024, 1, 1, 10, 0, 0))


def test_stock_minimo():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))

    farmacia_dramce.cria_variante(
        codigo=3456789,
        medicamento=Medicamento("Ibuprofeno", "Anti-inflamatórios não esteróides"),
        tamanho=60,
        dose_mg=400,
        stock_inicial=80,
        stock_minimo=60
    )

    check(len(farmacia_dramce.variantes), 1)
    ibuprofeno400x60 = farmacia_dramce.obtem_variante(3456789)
    assert ibuprofeno400x60 is not None
    check(ibuprofeno400x60.stock_atual, 80)
    check(ibuprofeno400x60.stock_minimo, 60)
    check(ibuprofeno400x60.em_alerta(), False, "ibuprofeno400x60 nao devia estar em alerta")


def test_venda():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    farmacia_dramce.cria_variante(
        codigo=1234567,
        medicamento=Medicamento("Paracetamol", "Analgésicos e Antipiréticos"),
        tamanho=20,
        dose_mg=1000,
        stock_inicial=50,
        stock_minimo=30
    )

    farmacia_dramce.vende_stock(codigo=1234567, quantidade=3, cliente=Cliente("João Pedro Silva", 100))

    paracetamol1000 = farmacia_dramce.obtem_variante(1234567)
    check(paracetamol1000.stock_atual, 47)
    check(paracetamol1000.movimentos[1].cliente.nome, "João Pedro Silva")
    assert isinstance(paracetamol1000.movimentos[1], Venda)


def test_receciona_stock():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    farmacia_dramce.cria_variante(
        codigo=2345678,
        medicamento=Medicamento("Ibuprofeno", "Anti-inflamatórios não esteróides"),
        tamanho=20,
        dose_mg=400,
        stock_inicial=70,
        stock_minimo=60
    )

    farmacia_dramce.receciona_stock(codigo=2345678, quantidade=30, fornecedor=Fornecedor("Plural", 345))

    ibuprofeno400x20 = farmacia_dramce.obtem_variante(2345678)
    check(ibuprofeno400x20.stock_atual, 100)
    check(ibuprofeno400x20.movimentos[1].fornecedor.nome, "Plural")


def test_ajusta_stock():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    farmacia_dramce.cria_variante(
        codigo=3456789,
        medicamento=Medicamento("Ibuprofeno", "Anti-inflamatórios não esteróides"),
        tamanho=60,
        dose_mg=400,
        stock_inicial=70,
        stock_minimo=60
    )

    farmacia_dramce.ajusta_stock(codigo=3456789, quantidade=30, motivo="roubo")

    ibuprofeno400x60 = farmacia_dramce.obtem_variante(3456789)
    check(ibuprofeno400x60.stock_atual, 30)
    check(ibuprofeno400x60.em_alerta(), True)
    check(len(ibuprofeno400x60.movimentos), 2)
    assert isinstance(ibuprofeno400x60.movimentos[1], Ajuste)
    check(ibuprofeno400x60.movimentos[1].motivo, "roubo")


def test_devolve_fornecedor():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    farmacia_dramce.cria_variante(
        codigo=2345678,
        medicamento=Medicamento("Ibuprofeno", "Anti-inflamatórios não esteróides"),
        tamanho=20,
        dose_mg=400,
        stock_inicial=100,
        stock_minimo=60
    )

    farmacia_dramce.devolve_stock_fornecedor(
        codigo=2345678, quantidade=3, fornecedor=Fornecedor("Alliance Healthcare", 200)
    )

    ibuprofeno400x20 = farmacia_dramce.obtem_variante(2345678)
    check(ibuprofeno400x20.stock_atual, 97)
    check(ibuprofeno400x20.movimentos[1].fornecedor.nome, "Alliance Healthcare")


def test_devolve_cliente():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    farmacia_dramce.cria_variante(
        codigo=2345678,
        medicamento=Medicamento("Ibuprofeno", "Anti-inflamatórios não esteróides"),
        tamanho=20,
        dose_mg=400,
        stock_inicial=100,
        stock_minimo=60
    )

    farmacia_dramce.devolve_venda_cliente(codigo=2345678, quantidade=1, cliente=Cliente("Maria Alice Ferreira", 58))

    ibuprofeno400x20 = farmacia_dramce.obtem_variante(2345678)
    check(ibuprofeno400x20.stock_atual, 101)
    check(ibuprofeno400x20.movimentos[1].cliente.nome, "Maria Alice Ferreira")


def test_alerta():
    farmacia_dramce = Farmacia(nome="Farmácia Dramce", obtem_tempo_atual=lambda: datetime(2024, 1, 1, 10, 0, 0))
    farmacia_dramce.cria_variante(
        codigo=2345678,
        medicamento=Medicamento("Ibuprofeno", "Anti-inflamatórios não esteróides"),
        tamanho=20,
        dose_mg=400,
        stock_inicial=100,
        stock_minimo=60
    )

    farmacia_dramce.devolve_stock_fornecedor(
        codigo=2345678, quantidade=45, fornecedor=Fornecedor("Alliance Healthcare", 200)
    )

    ibuprofeno400x20 = farmacia_dramce.obtem_variante(2345678)
    check(ibuprofeno400x20.stock_atual, 55)
    check(farmacia_dramce.obtem_alertas()[0].codigo, 2345678)
    check(ibuprofeno400x20.em_alerta(), True)


test_criar_variante()
test_stock_minimo()
test_venda()
test_receciona_stock()
test_ajusta_stock()
test_devolve_fornecedor()
test_devolve_cliente()
test_alerta()

print("✅")

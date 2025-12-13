from datetime import datetime

from farmacia import Farmacia
from medicamento import Medicamento
from movimento import Ajuste, Venda


def check(valor_atual, esperado, msg=""):
    if valor_atual != esperado:
        raise AssertionError(f"❌\n\tesperado: {esperado}\n\tobtido:   {valor_atual}\n\t{msg}")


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

ibuprofeno = Medicamento("Ibuprofeno", "Anti-inflamatórios não esteróides")
farmacia_dramce.cria_variante(
    codigo=2345678,
    medicamento=ibuprofeno,
    tamanho=20,
    dose_mg=400,
    stock_inicial=70,
    stock_minimo=60
)
check(len(farmacia_dramce.variantes), 2)
ibuprofeno400x20 = (farmacia_dramce.obtem_variante(2345678))
assert ibuprofeno400x20 is not None
check(ibuprofeno400x20.stock_atual, 70)
check(ibuprofeno400x20.em_alerta(), False, "ibuprofeno400x20 nao devia estar em alerta")

farmacia_dramce.cria_variante(
    codigo=3456789,
    medicamento=ibuprofeno,
    tamanho=60,
    dose_mg=400,
    stock_inicial=80,
    stock_minimo=60
)
check(len(farmacia_dramce.variantes), 3)
ibuprofeno400x60 = farmacia_dramce.obtem_variante(3456789)
assert ibuprofeno400x60 is not None
check(ibuprofeno400x60.stock_atual, 80)
check(ibuprofeno400x60.stock_minimo, 60)
check(ibuprofeno400x60.em_alerta(), False, "ibuprofeno400x60 nao devia estar em alerta")

farmacia_dramce.vende_stock(codigo=1234567, quantidade=3, cliente="João Pedro Silva")
check(paracetamol1000.stock_atual, 47)
check(paracetamol1000.movimentos[1].cliente, "João Pedro Silva")
assert isinstance(paracetamol1000.movimentos[1], Venda)

farmacia_dramce.receciona_stock(codigo=2345678, quantidade=30, fornecedor="Plural")
check(ibuprofeno400x20.stock_atual, 100)
check(ibuprofeno400x20.movimentos[1].fornecedor, "Plural")

farmacia_dramce.ajusta_stock(codigo=3456789, quantidade=30, motivo="roubo")
check(ibuprofeno400x60.stock_atual, 30)
check(ibuprofeno400x60.em_alerta(), True)
check(len(ibuprofeno400x60.movimentos), 2)
assert isinstance(ibuprofeno400x60.movimentos[1], Ajuste)
check(ibuprofeno400x60.movimentos[1].motivo, "roubo")

farmacia_dramce.devolve_stock_fornecedor(codigo=2345678, quantidade=3, fornecedor="Alliance Healthcare")
check(ibuprofeno400x20.stock_atual, 97)
check(ibuprofeno400x20.movimentos[2].fornecedor, "Alliance Healthcare")

farmacia_dramce.devolve_venda_cliente(codigo=2345678, quantidade=1, cliente="Maria Alice Ferreira")
check(ibuprofeno400x20.stock_atual, 98)
check(ibuprofeno400x20.movimentos[3].cliente, "Maria Alice Ferreira")

check(len(farmacia_dramce.obtem_alertas()), 1)
check(farmacia_dramce.obtem_alertas()[0].codigo, 3456789)

print("✅")

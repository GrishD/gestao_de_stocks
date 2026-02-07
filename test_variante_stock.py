from datetime import datetime

from cliente import Cliente
from fornecedor import Fornecedor
from medicamento import VarianteStock, Medicamento
from variante_stock import Ajuste, Venda, DevFornecedor, Compra, DevCliente, Saida


def test_criar_variante():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento(1234567, "paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
    )

    assert variante.stock_minimo == 0
    assert variante.stock_atual == 40
    assert variante.em_alerta() is False
    assert variante.codigo == 1234567, "código errado"
    assert variante.dose_mg == 1000, "dose mg errada"
    assert variante.medicamento == Medicamento(1234567, "paracetamol", "analgésicos e antipiréticos")
    assert variante.tamanho == 20


def test_ajuste():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento(1234567, "paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
    )

    variante.ajustar(Ajuste(data=datetime(2024, 1, 1, 10, 0, 0), valor=20, motivo="roubo"))

    assert variante.stock_atual == 20
    assert variante.em_alerta() is False
    assert len(variante.movimentos) == 1
    assert variante.movimentos[0].valor == 20
    assert variante.movimentos[0].descricao() == "Ajuste: roubo"


def test_venda():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento(1234567, "paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
    )

    variante.dar_saida(Venda(valor=2, cliente=Cliente("José Pedro Pinto", 1), data=datetime(2024, 1, 1, 10, 0, 0)))

    assert variante.stock_atual == 38
    assert len(variante.movimentos) == 1
    assert variante.movimentos[0].valor == 2
    assert variante.movimentos[0].descricao() == "Venda"
    assert variante.movimentos[0].cliente.nome == "José Pedro Pinto"


def test_dev_fornecedor():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento(1234567, "paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        stock_minimo=40,
    )

    variante.dar_saida(
        DevFornecedor(valor=2, fornecedor=Fornecedor("plural", 345), data=datetime(2024, 1, 1, 10, 0, 0))
    )

    assert variante.stock_atual == 38
    assert variante.em_alerta() is True
    assert variante.movimentos[0].fornecedor.nome == "plural"


def test_venda_com_alerta():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento(1234567, "paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
    )

    variante.dar_saida(Venda(valor=10, cliente=Cliente("Pedro Luís Sousa", 2), data=datetime(2024, 1, 1, 10, 0, 0)))

    assert variante.stock_atual == 30
    assert variante.em_alerta() is True
    assert variante.movimentos[0].cliente.nome == "Pedro Luís Sousa"


def test_compra():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento(1234567, "paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
    )

    variante.dar_entrada(Compra(valor=10, fornecedor=Fornecedor("plural", 345), data=datetime(2024, 1, 1, 10, 0, 0)))

    assert variante.stock_atual == 50
    assert variante.em_alerta() is False
    assert len(variante.movimentos) == 1
    assert variante.movimentos[0].valor == 10
    assert variante.movimentos[0].descricao() == "Compra Fornecedor"


def test_entrada_dev_cliente():
    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento(1234567, "paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
    )

    variante.dar_entrada(DevCliente(valor=10, cliente=Cliente("Paulo Santos", 3), data=datetime(2024, 1, 1, 10, 0, 0)))

    assert variante.stock_atual == 50
    assert variante.em_alerta() is False
    assert len(variante.movimentos) == 1
    assert variante.movimentos[0].valor == 10
    assert variante.movimentos[0].descricao() == "Devolução cliente"
    assert variante.movimentos[0].cliente.nome == "Paulo Santos"


# este teste prova que usar uma subclasse é possível e passa na mesa (LSP)
def test_compra_lsp():
    class SubTipoCompra(Compra):
        pass

    class SubTipoFornecedor(Fornecedor):
        pass

    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento(1234567, "paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
    )

    variante.dar_entrada(
        SubTipoCompra(valor=10, fornecedor=SubTipoFornecedor("plural", 345), data=datetime(2024, 1, 1, 10, 0, 0))
    )

    assert variante.stock_atual == 50
    assert variante.em_alerta() is False
    assert len(variante.movimentos) == 1
    assert variante.movimentos[0].valor == 10
    assert variante.movimentos[0].descricao() == "Compra Fornecedor"


# este teste prova que usar uma outra classe é possível e passa na mesa (OCP)
def test_roubo_ocp():
    class Roubo(Saida):
        def descricao(self):
            return "Roubo"

    variante = VarianteStock(
        codigo=1234567,
        dose_mg=1000,
        medicamento=Medicamento(1234567, "paracetamol", "analgésicos e antipiréticos"),
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
    )

    variante.dar_saida(
        Roubo(valor=10, data=datetime(2024, 1, 1, 10, 0, 0))
    )

    assert variante.stock_atual == 30
    assert variante.em_alerta() is True
    assert len(variante.movimentos) == 1
    assert variante.movimentos[0].valor == 10
    assert variante.movimentos[0].descricao() == "Roubo"


test_criar_variante()
test_ajuste()
test_venda()
test_dev_fornecedor()
test_venda_com_alerta()
test_compra()
test_compra_lsp()
test_roubo_ocp()
test_entrada_dev_cliente()
print("✅")

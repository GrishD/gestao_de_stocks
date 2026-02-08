from datetime import datetime

from model.cliente import Cliente
from model.fornecedor import Fornecedor
from model.medicamento import MedicamentoStock
from model.movimento import Ajuste, Venda, DevFornecedor, Compra, DevCliente, Saida


def test_criar_medicamento():
    medicamento = MedicamentoStock(
        codigo=1234567,
        dose_mg=1000,
        nome=  "paracetamol",
        tamanho=20,
        stock_atual=40,
    )

    assert medicamento.stock_minimo == 0
    assert medicamento.stock_atual == 40
    assert medicamento.em_alerta() is False
    assert medicamento.codigo == 1234567, "código errado"
    assert medicamento.dose_mg == 1000, "dose mg errada"
    assert medicamento.nome == "paracetamol"
    assert medicamento.tamanho == 20


def test_ajuste():
    medicamento = MedicamentoStock(
        codigo=1234567,
        dose_mg=1000,
        nome=  "paracetamol",
        tamanho=20,
        stock_atual=40,
    )

    medicamento.ajustar(Ajuste(data=datetime(2024, 1, 1, 10, 0, 0), valor=20, motivo="roubo"))

    assert medicamento.stock_atual == 20
    assert medicamento.em_alerta() is False
    assert len(medicamento.movimentos) == 1
    assert medicamento.movimentos[0].valor == 20
    assert medicamento.movimentos[0].descricao() == "Ajuste: roubo"


def test_venda():
    medicamento = MedicamentoStock(
        codigo=1234567,
        dose_mg=1000,
        nome= "paracetamol",
        tamanho=20,
        stock_atual=40,
    )

    medicamento.dar_saida(Venda(valor=2, cliente=Cliente("José Pedro Pinto", 1), data=datetime(2024, 1, 1, 10, 0, 0)))

    assert medicamento.stock_atual == 38
    assert len(medicamento.movimentos) == 1
    assert medicamento.movimentos[0].valor == 2
    assert medicamento.movimentos[0].descricao() == "Venda"
    assert medicamento.movimentos[0].cliente.nome == "José Pedro Pinto"


def test_dev_fornecedor():
    medicamento = MedicamentoStock(
        codigo=1234567,
        dose_mg=1000,
        nome=  "paracetamol",
        tamanho=20,
        stock_atual=40,
        stock_minimo=40,
    )

    medicamento.dar_saida(
        DevFornecedor(valor=2, fornecedor=Fornecedor("plural", 345), data=datetime(2024, 1, 1, 10, 0, 0))
    )

    assert medicamento.stock_atual == 38
    assert medicamento.em_alerta() is True
    assert medicamento.movimentos[0].fornecedor.nome == "plural"


def test_venda_com_alerta():
    medicamento = MedicamentoStock(
        codigo=1234567,
        dose_mg=1000,
        nome=  "paracetamol",
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
    )

    medicamento.dar_saida(Venda(valor=10, cliente=Cliente("Pedro Luís Sousa", 2), data=datetime(2024, 1, 1, 10, 0, 0)))

    assert medicamento.stock_atual == 30
    assert medicamento.em_alerta() is True
    assert medicamento.movimentos[0].cliente.nome == "Pedro Luís Sousa"


def test_compra():
    medicamento = MedicamentoStock(
        codigo=1234567,
        dose_mg=1000,
        nome= "paracetamol",
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
    )

    medicamento.dar_entrada(Compra(valor=10, fornecedor=Fornecedor("plural", 345), data=datetime(2024, 1, 1, 10, 0, 0)))

    assert medicamento.stock_atual == 50
    assert medicamento.em_alerta() is False
    assert len(medicamento.movimentos) == 1
    assert medicamento.movimentos[0].valor == 10
    assert medicamento.movimentos[0].descricao() == "Compra Fornecedor"


def test_entrada_dev_cliente():
    medicamento = MedicamentoStock(
        codigo=1234567,
        dose_mg=1000,
        nome=  "paracetamol",
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
    )

    medicamento.dar_entrada(DevCliente(valor=10, cliente=Cliente("Paulo Santos", 3), data=datetime(2024, 1, 1, 10, 0, 0)))

    assert medicamento.stock_atual == 50
    assert medicamento.em_alerta() is False
    assert len(medicamento.movimentos) == 1
    assert medicamento.movimentos[0].valor == 10
    assert medicamento.movimentos[0].descricao() == "Devolução cliente"
    assert medicamento.movimentos[0].cliente.nome == "Paulo Santos"


# este teste prova que usar uma subclasse é possível e passa na mesa (LSP)
def test_compra_lsp():
    class SubTipoCompra(Compra):
        pass

    class SubTipoFornecedor(Fornecedor):
        pass

    medicamento = MedicamentoStock(
        codigo=1234567,
        dose_mg=1000,
       nome="paracetamol",
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
    )

    medicamento.dar_entrada(
        SubTipoCompra(valor=10, fornecedor=SubTipoFornecedor("plural", 345), data=datetime(2024, 1, 1, 10, 0, 0))
    )

    assert medicamento.stock_atual == 50
    assert medicamento.em_alerta() is False
    assert len(medicamento.movimentos) == 1
    assert medicamento.movimentos[0].valor == 10
    assert medicamento.movimentos[0].descricao() == "Compra Fornecedor"


# este teste prova que usar uma outra classe é possível e passa na mesa (OCP)
def test_roubo_ocp():
    class Roubo(Saida):
        def descricao(self):
            return "Roubo"

    medicamento = MedicamentoStock(
        codigo=1234567,
        dose_mg=1000,
        nome= "paracetamol",
        tamanho=20,
        stock_atual=40,
        stock_minimo=35,
    )

    medicamento.dar_saida(
        Roubo(valor=10, data=datetime(2024, 1, 1, 10, 0, 0))
    )

    assert medicamento.stock_atual == 30
    assert medicamento.em_alerta() is True
    assert len(medicamento.movimentos) == 1
    assert medicamento.movimentos[0].valor == 10
    assert medicamento.movimentos[0].descricao() == "Roubo"


test_criar_medicamento()
test_ajuste()
test_venda()
test_dev_fornecedor()
test_venda_com_alerta()
test_compra()
test_compra_lsp()
test_roubo_ocp()
test_entrada_dev_cliente()
print("✅")

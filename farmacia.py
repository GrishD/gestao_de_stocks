from datetime import datetime
from typing import Callable

from gestao_medicamentos import GestaoMedicamento, MedicamentoInexistente
from model.movimento import Compra, Venda, Ajuste, DevFornecedor, DevCliente

class Farmacia(GestaoMedicamento):

    def __init__(self, nome: str, obtem_tempo_atual: Callable[[], datetime] = datetime.now):
        GestaoMedicamento.__init__(self, obtem_tempo_atual=obtem_tempo_atual)
        self.nome = nome

    def vende_stock(self, codigo: int, quantidade: int, codigo_cliente: int):
        med = self.obtem_medicamento(codigo)
        if med is None:
            raise MedicamentoInexistente(f"código {codigo} não existe")
        med.dar_saida(Venda(data=self.obtem_tempo_atual(), valor=quantidade, codigo_cliente=codigo_cliente))

    def receciona_stock(self, codigo: int, quantidade: int, codigo_fornecedor: int):
        med = self.obtem_medicamento(codigo)
        if med is None:
            raise MedicamentoInexistente(f"código {codigo} não existe")
        med.dar_entrada(Compra(data=self.obtem_tempo_atual(), valor=quantidade, codigo_fornecedor= codigo_fornecedor))

    def ajusta_stock(self, codigo: int, quantidade: int, motivo: str):
        med = self.obtem_medicamento(codigo)
        if med is None:
            raise MedicamentoInexistente(f"código {codigo} não existe")
        med.ajustar(Ajuste(data=self.obtem_tempo_atual(), valor=quantidade, motivo=motivo))

    def devolve_stock_fornecedor(self, codigo: int, quantidade: int, codigo_fornecedor: int):
        med = self.obtem_medicamento(codigo)
        if med is None:
            raise MedicamentoInexistente(f"código {codigo} não existe")
        med.dar_saida(DevFornecedor(data=self.obtem_tempo_atual(), valor=quantidade, codigo_fornecedor= codigo_fornecedor))

    def devolve_venda_cliente(self, codigo: int, quantidade: int, codigo_cliente: int):
        med = self.obtem_medicamento(codigo)
        if med is None:
            raise MedicamentoInexistente(f"código {codigo} não existe")
        med.dar_entrada(DevCliente(data=self.obtem_tempo_atual(), valor=quantidade, codigo_cliente=codigo_cliente))

    # retorna apenas medicamentos em alerta (filtro)
    def obtem_alertas(self):
        alertas = []
        for med in self.medicamentos:
            if med.em_alerta():
                alertas.append(med)
        return alertas


# TODO: Obter info cliente (produto)
# TODO: procurar cliente por nome
# TODO: Obter info fornecedor (produto)
# TODO: procurar fornecedor por nome
# TODO: procurar medicamentos stock

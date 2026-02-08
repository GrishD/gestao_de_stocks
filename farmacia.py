from datetime import datetime
from typing import Callable

from model.fornecedor import Fornecedor
from gestao_medicamentos import GestaoMedicamento
from model.movimento import Compra, Venda, Ajuste, DevFornecedor, DevCliente

class Farmacia(GestaoMedicamento):

    def __init__(self, nome: str, obtem_tempo_atual: Callable[[], datetime] = datetime.now):
        GestaoMedicamento.__init__(self, obtem_tempo_atual=obtem_tempo_atual)
        self.nome = nome

    def vende_stock(self, codigo: int, quantidade: int, codigo_cliente: int):
        v = self.obtem_medicamento(codigo)
        if v:
            v.dar_saida(Venda(data=self.obtem_tempo_atual(), valor=quantidade, codigo_cliente=codigo_cliente))

    def receciona_stock(self, codigo: int, quantidade: int, fornecedor: Fornecedor):
        v = self.obtem_medicamento(codigo)
        if v:
            v.dar_entrada(Compra(data=self.obtem_tempo_atual(), valor=quantidade, fornecedor=fornecedor))

    def ajusta_stock(self, codigo: int, quantidade: int, motivo: str):
        v = self.obtem_medicamento(codigo)
        if v:
            v.ajustar(Ajuste(data=self.obtem_tempo_atual(), valor=quantidade, motivo=motivo))

    def devolve_stock_fornecedor(self, codigo: int, quantidade: int, fornecedor: Fornecedor):
        v = self.obtem_medicamento(codigo)
        if v:
            v.dar_saida(DevFornecedor(data=self.obtem_tempo_atual(), valor=quantidade, fornecedor=fornecedor))

    def devolve_venda_cliente(self, codigo: int, quantidade: int, codigo_cliente: int):
        v = self.obtem_medicamento(codigo)
        if v:
            v.dar_entrada(DevCliente(data=self.obtem_tempo_atual(), valor=quantidade, codigo_cliente=codigo_cliente))

    # retorna apenas medicamentos em alerta (filtro)
    def obtem_alertas(self):
        alertas = []
        for v in self.medicamentos:
            if v.em_alerta():
                alertas.append(v)
        return alertas


# TODO: Obter info cliente (produto)
# TODO: procurar cliente por nome
# TODO: Obter info fornecedor (produto)
# TODO: procurar fornecedor por nome
# TODO: procurar medicamentos stock

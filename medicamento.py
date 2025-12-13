from dataclasses import dataclass, field
from datetime import datetime
from typing import Callable

from cliente import Cliente
from fornecedor import Fornecedor
from movimento import Movimento, Ajuste, MovimentoInicial, Venda, DevFornecedor, Compra, DevCliente


@dataclass
class Medicamento:
    nome: str
    classe: str


@dataclass
class VarianteStock:
    codigo: int
    dose_mg: int
    tamanho: int
    medicamento: Medicamento
    # utilização de duck typing pois esperamos que algo nos dê uma data sem saber como
    # isto permite facilidade de testar este código e não depender diretamente da data do sistema
    obtem_tempo_atual: Callable[[], datetime]
    stock_atual: int = 0
    stock_minimo: int = 0
    movimentos: list[Movimento] = field(default_factory=list)

    def __post_init__(self):
        movimento = MovimentoInicial(data=self.obtem_tempo_atual(), valor=self.stock_atual)
        self.movimentos.append(movimento)

    def receber(self, valor: int, fornecedor: Fornecedor):
        self.stock_atual += valor
        movimento = Compra(data=self.obtem_tempo_atual(), valor=valor, fornecedor=fornecedor)
        self.movimentos.append(movimento)

    def devolver_por_cliente(self, valor: int, cliente: Cliente):
        self.stock_atual += valor
        movimento = DevCliente(data=self.obtem_tempo_atual(), valor=valor, cliente=cliente)
        self.movimentos.append(movimento)

    def vender(self, valor: int, cliente: Cliente):
        self.stock_atual -= valor
        movimento = Venda(data=self.obtem_tempo_atual(), valor=valor, cliente=cliente)
        self.movimentos.append(movimento)

    def devolver_fornecedor(self, valor: int, fornecedor: Fornecedor):
        self.stock_atual -= valor
        movimento = DevFornecedor(data=self.obtem_tempo_atual(), valor=valor, fornecedor=fornecedor)
        self.movimentos.append(movimento)

    def ajustar(self, valor: int, motivo: str):
        self.stock_atual = valor
        movimento = Ajuste(data=self.obtem_tempo_atual(), valor=valor, motivo=motivo)
        self.movimentos.append(movimento)

    def em_alerta(self):
        return self.stock_atual <= self.stock_minimo

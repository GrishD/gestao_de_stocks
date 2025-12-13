from dataclasses import dataclass, field
from datetime import datetime

from fornecedor import Fornecedor
from movimento import Movimento, Ajuste, MovimentoInicial, Venda, DevFornecedor, Compra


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
    stock_atual: int = 0
    stock_minimo: int = 0
    movimentos: list[Movimento] = field(default_factory=list)

    def __post_init__(self):
        movimento = MovimentoInicial(data=datetime.now(), valor=self.stock_atual)
        self.movimentos.append(movimento)

    def receber(self, valor: int):
        self.stock_atual += valor
        movimento = Compra(data=datetime.now(), valor=valor)
        self.movimentos.append(movimento)

    def devolver_por_cliente(self, valor: int):
        self.stock_atual += valor
        movimento = Compra(data=datetime.now(), valor=valor)
        self.movimentos.append(movimento)

    def vender(self, valor: int):
        self.stock_atual -= valor
        movimento = Venda(data=datetime.now(), valor=valor)
        self.movimentos.append(movimento)

    def dev_fornecedor(self, valor: int, fornecedor: Fornecedor):
        self.stock_atual -= valor
        movimento = DevFornecedor(data=datetime.now(), valor=valor, fornecedor=fornecedor)
        self.movimentos.append(movimento)
        self.movimentos.append(movimento)

    def ajustar(self, valor: int, motivo: str):
        self.stock_atual = valor
        movimento = Ajuste(data=datetime.now(), valor=valor, motivo=motivo)
        self.movimentos.append(movimento)

    def em_alerta(self):
        return self.stock_atual <= self.stock_minimo

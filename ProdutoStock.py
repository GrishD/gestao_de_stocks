from dataclasses import dataclass, field
from datetime import datetime

from movimento import MovimentoStock


@dataclass
class ProdutoStock:
    codigo : int
    nome : str
    dose_mg : int
    tamanho : int
    stock_atual : int = 0
    stock_minimo : int = 0
    movimentos: list[MovimentoStock] = field(default_factory=list)

    def __post_init__(self):
        movimento = MovimentoStock(data = datetime.now(), motivo = "entrada inicial", valor = self.stock_atual)
        self.movimentos.append(movimento)

    def receber (self, valor: int):
        self.stock_atual += valor
        movimento = MovimentoStock(data = datetime.now(), motivo = "entrada de stock", valor = valor)
        self.movimentos.append(movimento)

    def vender (self, valor: int):
        self.stock_atual -= valor
        movimento = MovimentoStock(data = datetime.now(), motivo = "saida de stock", valor = valor)
        self.movimentos.append(movimento)

    def ajustar (self, valor: int):
        self.stock_atual = valor
        movimento = MovimentoStock(data = datetime.now(), motivo = "ajuste de stock", valor = valor)
        self.movimentos.append(movimento)

    def em_alerta (self):
        return self.stock_atual <= self.stock_minimo




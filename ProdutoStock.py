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

    def entrada_stock (self, valor: int):
        self.stock_atual += valor
        movimento = MovimentoStock(data = datetime.now(), motivo = "entrada de stock", valor = valor)
        self.movimentos.append(movimento)

    def saida_stock (self, valor: int):
        self.stock_atual -= valor
        movimento = MovimentoStock(data = datetime.now(), motivo = "saida de stock", valor = valor)
        self.movimentos.append(movimento)

    def ajuste_stock (self, valor: int):
        self.stock_atual = valor
        movimento = MovimentoStock(data = datetime.now(), motivo = "ajuste de stock", valor = valor)
        self.movimentos.append(movimento)

    def em_alerta (self):
        return self.stock_atual <= self.stock_minimo




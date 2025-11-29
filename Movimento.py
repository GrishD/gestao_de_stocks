from dataclasses import dataclass
from datetime import datetime


@dataclass
class Movimento:
    data: datetime
    valor: int

    def descricao(self):
        return "Movimento inicial"


@dataclass
class Entrada(Movimento):
    def descricao(self):
        return "Entrada"


@dataclass
class Saida(Movimento):
    def descricao(self):
        return "Venda"


@dataclass
class Ajuste(Movimento):
    motivo: str

    def descricao(self):
        return f"Ajuste: {self.motivo}"

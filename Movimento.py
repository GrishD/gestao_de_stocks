from dataclasses import dataclass
from datetime import datetime

@dataclass
class Movimento:
    data: datetime
    valor: int

@dataclass
class Entrada(Movimento):
    pass

@dataclass
class Saida(Movimento):
    pass

@dataclass
class Ajuste(Movimento):
    motivo: str
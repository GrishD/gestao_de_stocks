from dataclasses import dataclass
from datetime import datetime


@dataclass
class MovimentoStock:
    data: datetime
    motivo: str
    valor: int


import abc
from abc import ABC
from dataclasses import dataclass
from datetime import datetime

from model.cliente import Cliente
from model.fornecedor import Fornecedor


@dataclass
# entradas/saidas delta de unidades, no ajuste: valor absoluto
# ABC identificada na AF5.1 para descrição
class Movimento(abc.ABC):
    data: datetime
    valor: int

    @abc.abstractmethod
    def descricao(self):
        pass


@dataclass
# ABC identificada na AF5.1 para descrição
class Entrada(Movimento, ABC):
    def __post_init__(self):
        if self.valor <= 0:
            raise EntradaNegativa("valor de entrada deve ser positivo")


class EntradaNegativa(Exception):
    """Tentativa de entrada com quantidade não positiva."""


@dataclass
class Compra(Entrada):
    fornecedor: Fornecedor

    def descricao(self):
        return "Compra Fornecedor"


@dataclass
class DevCliente(Entrada):
    cliente: Cliente

    def descricao(self):
        return "Devolução cliente"


@dataclass
# ABC identificada na AF5.1 para descrição
class Saida(Movimento, ABC):
    def __post_init__(self):
        if self.valor <= 0:
            raise SaidaNegativa("valor de saida deve ser positivo")


class SaidaNegativa(Exception):
    """Tentativa de saída com quantidade não positiva."""


@dataclass
class Venda(Saida):
    cliente: Cliente

    def descricao(self):
        return "Venda"


@dataclass
class DevFornecedor(Saida):
    fornecedor: Fornecedor

    def descricao(self):
        return "Devolução Fornecedor"


@dataclass
class Ajuste(Movimento):
    motivo: str

    def __post_init__(self):
        if self.valor < 0:
            raise AjusteNegativo("ajuste não pode ser negativo")

    def descricao(self):
        return f"Ajuste: {self.motivo}"


class AjusteNegativo(Exception):
    """Tentativa de ajustar stock para um valor negativo."""

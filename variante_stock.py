import abc
from abc import ABC
from dataclasses import dataclass
from datetime import datetime

from cliente import Cliente
from fornecedor import Fornecedor


# entradas/saidas delta de unidades, no ajuste: valor absoluto
@dataclass
class Movimento(abc.ABC):
    data: datetime
    valor: int

    @abc.abstractmethod
    def descricao(self):
        pass


@dataclass
class Entrada(Movimento, ABC):
    def __post_init__(self):
        if self.valor <= 0:
            raise EntradaNegativa("valor de entrada deve ser positivo")


class EntradaNegativa(Exception):
    """Tentativa de entrada com quantidade não positiva."""


@dataclass
class MovimentoInicial(Entrada):

    def descricao(self):
        return "Movimento inicial"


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

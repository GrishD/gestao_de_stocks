import abc
from abc import ABC
from dataclasses import dataclass
from datetime import datetime

from cliente import Cliente
from fornecedor import Fornecedor


@dataclass
class Movimento(abc.ABC):
    data: datetime
    valor: int

    @abc.abstractmethod
    def descricao(self):
        pass


# deveria herdar de Entrada mas para utilizar o conceito de duck typing resolvi colocar assim
@dataclass
class MovimentoInicial:
    data: datetime
    valor: int

    def descricao(self):
        return "Movimento inicial"


@dataclass
class Entrada(Movimento, ABC):
    pass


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
    pass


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

    def descricao(self):
        return f"Ajuste: {self.motivo}"

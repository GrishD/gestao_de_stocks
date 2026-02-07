from dataclasses import dataclass

from movimento import Movimento, Ajuste, Entrada, Saida


@dataclass
class Medicamento:
    codigo: int
    nome: str
    classe: str

class Variante:
    def __init__(self, codigo: int, dose_mg: int, tamanho: int):
        if codigo <= 0:
            raise CodigoInvalido("código deve ser positivo")
        if dose_mg <= 0:
            raise DoseInvalida("dose_mg deve ser positiva")
        if tamanho <= 0:
            raise TamanhoInvalido("tamanho deve ser positivo")
        self.codigo = codigo
        self.dose_mg = dose_mg
        self.tamanho = tamanho

class Stock:
    # histórico de movimentos para obter relatórios respeitando a ordem cronológica
    # uso de default_factory para criar uma lista nova por instância e evitar partilha da lista entre objetos
    def __init__(
        self,
        medicamento: Medicamento,
        stock_atual: int = 0,
        stock_minimo: int = 0,
        movimentos: list[Movimento] | None = None,
    ):
        if stock_atual < 0:
            raise StockInicialNegativo("stock inicial não pode ser negativo")
        self.medicamento = medicamento
        self.stock_atual = stock_atual
        self.stock_minimo = stock_minimo
        self.movimentos = [] if movimentos is None else movimentos

    def dar_entrada(self, entrada: Entrada):
        self.stock_atual += entrada.valor
        self.movimentos.append(entrada)

    def dar_saida(self, saida: Saida):
        self.stock_atual -= saida.valor
        self.movimentos.append(saida)

    # representa o stock total (não um delta)
    def ajustar(self, ajuste: Ajuste):
        self.stock_atual = ajuste.valor
        self.movimentos.append(ajuste)

    # alerta quando o stock está igual ou inferior ao mínimo
    def em_alerta(self):
        return self.stock_atual <= self.stock_minimo

class VarianteStock(Variante, Stock):
    def __init__(
        self,
        codigo: int,
        dose_mg: int,
        tamanho: int,
        medicamento: Medicamento,
        stock_atual: int = 0,
        stock_minimo: int = 0,
    ):
        Variante.__init__(self, codigo=codigo, dose_mg=dose_mg, tamanho=tamanho)
        Stock.__init__(
            self,
            medicamento=medicamento,
            stock_atual=stock_atual,
            stock_minimo=stock_minimo,
        )


class CodigoInvalido(ValueError):
    """Código de variante deve ser positivo."""


class DoseInvalida(ValueError):
    """Dose deve ser positiva."""


class TamanhoInvalido(ValueError):
    """Tamanho deve ser positivo."""


class StockInicialNegativo(ValueError):
    """Stock inicial não pode ser negativo."""

from dataclasses import dataclass, field

from variante_stock import Movimento, Ajuste, Entrada, Saida


@dataclass
class Medicamento:
    codigo: int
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
    # histórico de movimentos para obter relatórios respeitando a ordem cronológica
    # uso de default_factory para criar uma lista nova por instância e evitar partilha da lista entre objetos
    movimentos: list[Movimento] = field(default_factory=list)

    def __post_init__(self):
        if self.codigo <= 0:
            raise CodigoInvalido("codigo deve ser positivo")
        if self.dose_mg <= 0:
            raise DoseInvalida("dose_mg deve ser positiva")
        if self.tamanho <= 0:
            raise TamanhoInvalido("tamanho deve ser positivo")
        if self.stock_atual < 0:
            raise StockInicialNegativo("stock inicial não pode ser negativo")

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


class CodigoInvalido(ValueError):
    """Código de variante deve ser positivo."""


class DoseInvalida(ValueError):
    """Dose deve ser positiva."""


class TamanhoInvalido(ValueError):
    """Tamanho deve ser positivo."""


class StockInicialNegativo(ValueError):
    """Stock inicial não pode ser negativo."""

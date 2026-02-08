from model.movimento import Movimento, Ajuste, Entrada, Saida


class Medicamento:
    def __init__(self, *, codigo: int, nome: str, dose_mg: int, tamanho: int, **kwargs):
        if codigo <= 0:
            raise CodigoInvalido("código deve ser positivo")
        if dose_mg <= 0:
            raise DoseInvalida("dose_mg deve ser positiva")
        if tamanho <= 0:
            raise TamanhoInvalido("tamanho deve ser positivo")
        self.codigo = codigo
        self.nome = nome
        self.dose_mg = dose_mg
        self.tamanho = tamanho
        super().__init__(**kwargs)


class Stock:
    # histórico de movimentos para obter relatórios respeitando a ordem cronológica
    # uso de default_factory para criar uma lista nova por instância e evitar partilha da lista entre objetos
    def __init__(
            self,
            *,
            stock_atual: int = 0,
            stock_minimo: int = 0,
            movimentos: list[Movimento] | None = None,
            **kwargs,
    ):
        if stock_atual < 0:
            raise StockInicialNegativo("stock inicial não pode ser negativo")
        self.stock_atual = stock_atual
        self.stock_minimo = stock_minimo
        self.movimentos = [] if movimentos is None else movimentos
        super().__init__(**kwargs)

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


class MedicamentoStock(Medicamento, Stock):
    def __init__(
            self,
            codigo: int,
            nome: str,
            dose_mg: int,
            tamanho: int,
            stock_atual: int = 0,
            stock_minimo: int = 0,
    ):
        super().__init__(
            codigo=codigo,
            nome=nome,
            dose_mg=dose_mg,
            tamanho=tamanho,
            stock_atual=stock_atual,
            stock_minimo=stock_minimo,
        )


class CodigoInvalido(ValueError):
    """Código de medicamento deve ser positivo."""


class DoseInvalida(ValueError):
    """Dose deve ser positiva."""


class TamanhoInvalido(ValueError):
    """Tamanho deve ser positivo."""


class StockInicialNegativo(ValueError):
    """Stock inicial não pode ser negativo."""

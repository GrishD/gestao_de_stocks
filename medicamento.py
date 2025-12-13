from dataclasses import dataclass, field

from movimento import Movimento, Ajuste, Entrada, Saida


@dataclass
class Medicamento:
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
    movimentos: list[Movimento] = field(default_factory=list)

    def dar_entrada(self, entrada: Entrada):
        self.stock_atual += entrada.valor
        self.movimentos.append(entrada)

    def dar_saida(self, saida: Saida):
        self.stock_atual -= saida.valor
        self.movimentos.append(saida)

    def ajustar(self, ajuste: Ajuste):
        self.stock_atual = ajuste.valor
        self.movimentos.append(ajuste)

    def em_alerta(self):
        return self.stock_atual <= self.stock_minimo

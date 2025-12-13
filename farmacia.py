from dataclasses import dataclass, field
from datetime import datetime

from medicamento import VarianteStock, Medicamento, Cliente, Fornecedor


@dataclass
class Farmacia:
    nome: str
    variantes: list[VarianteStock] = field(default_factory=list)

    def cria_variante(
            self,
            medicamento: Medicamento,
            codigo: int,
            tamanho: int,
            dose_mg: int,
            stock_inicial: int,
            stock_minimo: int
    ):
        # TODO: verificar se código já existe
        variante = VarianteStock(
            medicamento=medicamento,
            codigo=codigo,
            tamanho=tamanho,
            dose_mg=dose_mg,
            stock_atual=stock_inicial,
            stock_minimo=stock_minimo,
            obtem_tempo_atual=datetime.now
        )
        self.variantes.append(variante)

    def obtem_variante(self, codigo: int):
        for variante in self.variantes:
            if variante.codigo == codigo:
                return variante

    def vende_stock(self, codigo: int, quantidade: int, cliente: Cliente):
        v = self.obtem_variante(codigo)
        if v:
            v.vender(quantidade, cliente)

    def receciona_stock(self, codigo: int, quantidade: int, fornecedor: Fornecedor):
        v = self.obtem_variante(codigo)
        if v:
            v.receber(quantidade, fornecedor)

    def ajusta_stock(self, codigo: int, quantidade: int, motivo: str):
        v = self.obtem_variante(codigo)
        if v:
            v.ajustar(quantidade, motivo)

    def devolve_stock_fornecedor(self, codigo: int, quantidade: int, fornecedor: Fornecedor):
        v = self.obtem_variante(codigo)
        if v:
            v.devolver_fornecedor(quantidade, fornecedor)

    def devolve_venda_cliente(self, codigo: int, quantidade: int, cliente: Cliente):
        v = self.obtem_variante(codigo)
        if v:
            v.devolver_por_cliente(quantidade, cliente)

    def obtem_alertas(self):
        alertas = []
        for v in self.variantes:
            if v.em_alerta():
                alertas.append(v)
        return alertas

# TODO: Obter info cliente (produto)
# TODO: procurar cliente por nome
# TODO: Obter info fornecedor (produto)
# TODO: procurar fornecedor por nome
# TODO: procurar variantes stock

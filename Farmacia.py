from dataclasses import dataclass, field

from VarianteStock import VarianteStock


@dataclass
class Farmacia:
    nome: str
    produtos: list[VarianteStock] = field(default_factory=list)

    def cria_variante(self, nome: str, codigo: int, tamanho: int, dose_mg: int, stock_inicial: int, stock_minimo: int):
        # TODO: verificar se código já existe
        produto = VarianteStock(
            nome=nome,
            codigo=codigo,
            tamanho=tamanho,
            dose_mg=dose_mg,
            stock_atual=stock_inicial,
            stock_minimo=stock_minimo
        )
        self.produtos.append(produto)

    def obtem_variante(self, codigo: int):
        for p in self.produtos:
            if p.codigo == codigo:
                return p

    def vende_stock(self, codigo: int, quantidade: int):
        p = self.obtem_variante(codigo)
        if p:
            p.vender(quantidade)

    def receciona_stock(self, codigo: int, quantidade: int):
        p = self.obtem_variante(codigo)
        if p:
            p.receber(quantidade)

    def ajusta_stock(self, codigo: int, quantidade: int, motivo: str):
        p = self.obtem_variante(codigo)
        if p:
            p.ajustar(quantidade, motivo)

    def obtem_alertas(self):
        alertas = []
        for p in self.produtos:
            if p.em_alerta():
                alertas.append(p)
        return alertas

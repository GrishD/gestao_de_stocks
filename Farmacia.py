from dataclasses import dataclass, field
from ProdutoStock import ProdutoStock


@dataclass
class Farmacia:
    nome: str
    produtos: list[ProdutoStock] = field(default_factory=list)

    def cria_produto(self, nome: str, codigo: int, tamanho: int, dose_mg: int, stock_inicial: int, stock_minimo: int):
        produto = ProdutoStock(
            nome=nome,
            codigo=codigo,
            tamanho=tamanho,
            dose_mg=dose_mg,
            stock_atual=stock_inicial,
            stock_minimo=stock_minimo
        )
        self.produtos.append(produto)

    # TODO: verificar se código já existe

    def obter_produto(self, codigo: int):
        for p in self.produtos:
            if p.codigo == codigo:
                return p

    def vender_stock(self, codigo: int, quantidade: int):
        p = self.obter_produto(codigo)
        if p:
            p.vender(quantidade)

    def rececionar_stock(self, codigo: int, quantidade: int):
        p = self.obter_produto(codigo)
        if p:
            p.receber(quantidade)

    def ajustar_stock(self, codigo: int, quantidade: int):
        p = self.obter_produto(codigo)
        if p:
            p.ajustar(quantidade)

    def obter_alertas(self):
        alertas = []
        for p in self.produtos:
            if p.em_alerta():
                alertas.append(p)
        return alertas

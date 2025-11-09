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
         stock_minimo= stock_minimo
     )
     self.produtos.append(produto)
    #TODO: verificar se código já existe

    def vender_stock(self, codigo: int, quantidade: int):
        for p in self.produtos:
            if p.codigo == codigo:
                p.vender(quantidade)
                return

    def rececionar_stock(self, codigo: int, quantidade: int):
        for p in self.produtos:
            if p.codigo == codigo:
                p.receber(quantidade)
                return

    def ajustar_stock(self, codigo: int, quantidade: int):
        for p in self.produtos:
            if p.codigo == codigo:
                p.ajustar(quantidade)
                return

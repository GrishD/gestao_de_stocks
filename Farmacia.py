from dataclasses import dataclass, field
from ProdutoStock import ProdutoStock

@dataclass
class Farmacia:
    nome: str
    produtos: list[ProdutoStock] = field(default_factory=list)


    def cria_produto(self, nome: str, codigo: int, tamanho: int, dose_mg: int, stock_inicial: int):
     produto = ProdutoStock(
         nome=nome,
         codigo=codigo,
         tamanho=tamanho,
         dose_mg=dose_mg,
         stock_atual=stock_inicial,
         stock_minimo=0,
     )
     self.produtos.append(produto)


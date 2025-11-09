from Farmacia import Farmacia
from ProdutoStock import ProdutoStock

farmacia_dramce =Farmacia(nome= "Farmácia Dramce")
farmacia_dramce.cria_produto(
    codigo= 1234567,
    nome= "paracetamol",
    tamanho = 20,
    dose_mg = 1000,
    stock_inicial = 50
)


paracetamol1000x20 = ProdutoStock(
    codigo=1234567,
    nome="paracetamol",
    tamanho=20,
    dose_mg=1000,
    stock_atual=100,
    stock_minimo=95,
)
print(paracetamol1000x20)

ibuprofeno400x20 = ProdutoStock(
    codigo=2345678,
    nome="ibuprofeno400x20",
    tamanho=20,
    dose_mg=400,
    stock_atual=80,
    stock_minimo=70,
)
print(ibuprofeno400x20)

ibuprofeno400x60 = ProdutoStock(
    codigo=2345678,
    nome="ibuprofeno400x60",
    tamanho=60,
    dose_mg=400,
    stock_atual=80,
    stock_minimo=70,
)
print(ibuprofeno400x60)

print (paracetamol1000x20.em_alerta())

paracetamol1000x20.vender(10)
print(paracetamol1000x20.em_alerta())
ibuprofeno400x20.receber(20)
ibuprofeno400x20.vender(40)
print(ibuprofeno400x20.em_alerta())
print(ibuprofeno400x20)
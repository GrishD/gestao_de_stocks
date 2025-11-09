from Farmacia import Farmacia

farmacia_dramce =Farmacia(nome= "Farmácia Dramce")
farmacia_dramce.cria_produto(
    codigo= 1234567,
    nome= "Paracetamol",
    tamanho = 20,
    dose_mg = 1000,
    stock_inicial= 50
)

farmacia_dramce.cria_produto(
    codigo=2345678,
    nome="Ibuprofeno",
    tamanho=20,
    dose_mg=400,
    stock_inicial=70
)

farmacia_dramce.cria_produto(
    codigo=2345678,
    nome="Ibuprofeno",
    tamanho=60,
    dose_mg=400,
    stock_inicial=80
)

print(farmacia_dramce.produtos)


from Farmacia import Farmacia

farmacia_dramce =Farmacia(nome= "Farmácia Dramce")
farmacia_dramce.cria_produto(
    codigo= 1234567,
    nome= "paracetamol",
    tamanho = 20,
    dose_mg = 1000,
    stock_inicial= 50
)

farmacia_dramce.cria_produto(
    codigo=2345678,
    nome="ibuprofeno",
    tamanho=20,
    dose_mg=400,
    stock_inicial=70
)

farmacia_dramce.cria_produto(
    codigo=2345678,
    nome="ibuprofeno",
    tamanho=60,
    dose_mg=400,
    stock_inicial=80
)


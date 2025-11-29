from Farmacia import Farmacia

farmacia_dramce = Farmacia(nome="Farmácia Dramce")
farmacia_dramce.cria_variante(
    codigo=1234567,
    nome="Paracetamol",
    tamanho=20,
    dose_mg=1000,
    stock_inicial=50,
    stock_minimo=45
)

farmacia_dramce.cria_variante(
    codigo=2345678,
    nome="Ibuprofeno",
    tamanho=20,
    dose_mg=400,
    stock_inicial=70,
    stock_minimo=60
)

farmacia_dramce.cria_variante(
    codigo=3456789,
    nome="Ibuprofeno",
    tamanho=60,
    dose_mg=400,
    stock_inicial=80,
    stock_minimo=60
)

farmacia_dramce.vende_stock(codigo=1234567, quantidade=3)

farmacia_dramce.receciona_stock(codigo=2345678, quantidade=30)

farmacia_dramce.ajusta_stock(codigo=3456789, quantidade=30, motivo="roubo")

# print(farmacia_dramce.obter_produto(2345678))
print(farmacia_dramce.obtem_alertas())

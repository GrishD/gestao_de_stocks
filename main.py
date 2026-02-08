from farmacia import Farmacia


def _mostrar_menu() -> None:
    print("\n=== Menu Farmacia ===")
    print("1. Criar medicamento")
    print("2. Listar medicamentos")
    print("3. Vender medicamento")
    print("X. Sair")


def _ler_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("Entrada invalida. Tente novamente.")

def _ler_char(msg: str) -> str:
    while True:
        try:
            return str(input(msg).strip())
        except ValueError:
            print("Entrada invalida. Tente novamente.")


def main() -> None:
    farmacia_dramce = Farmacia(nome="Farmácia Dramce")
    while True:
        _mostrar_menu()
        escolha = _ler_char("Opção: ")
        if escolha =='1':
            codigo= _ler_int(" Introduza o código do medicamento: ")
            nome= input(" Introduza o nome do medicamento: ")
            dose = _ler_int(" Introduza a dose: ")
            tamanho = _ler_int(" Introduza o tamanho: ")
            stock_inicial = _ler_int(" Introduza o stock inicial: ")
            stock_minimo = _ler_int(" Introduza o stock minimo: ")
            farmacia_dramce.cria_medicamento(codigo, nome, dose, tamanho, stock_inicial, stock_minimo)

        elif escolha == '2':
            for med in farmacia_dramce.medicamentos:
                print(med.codigo, med.nome, med.dose_mg, med.stock_atual)

        elif escolha == '3':
            codigo_med = _ler_int("Codigo do medicamento ")
            quantidade = _ler_int("Quantidade: ")
            codigo_cliente = _ler_int("Codigo do cliente: ")
            farmacia_dramce.vende_stock(codigo_med, quantidade,codigo_cliente)

            print("Venda registada")

        elif escolha == 'X':
            print("A sair...")
        else:
            print("Opção inválida.")



if __name__ == "__main__":
    main()


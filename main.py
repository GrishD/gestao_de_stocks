from farmacia import Farmacia


def _mostrar_menu() -> None:
    print("\n=== Menu Farmacia ===")
    print("1. Criar medicamento")
    print("2. Listar medicamentos")
    print("3. Criar variante de medicamento")
    print("X. Sair")


def main() -> None:
    farmacia_dramce = Farmacia(nome="Farmácia Dramce")
    while True:
        _mostrar_menu()
        escolha = _ler_int("Opção: ")
        if escolha =='1':
            codigo= _ler_int(" Introduza o código do medicamento: ")
            nome= input(" Introduza o nome do medicamento: ")
            classe= input(" Introduza o classe: ")
            farmacia_dramce.cria_medicamento(codigo, nome, classe)
            break
        if escolha == 2:
            for med in farmacia_dramce.medicamentos:
                print(med)
            break
        if escolha == 3:
            codigo_med = _ler_int("Introduza o código do medicamento: ")
            codigo_variante = _ler_int("Introduza o código da variante: ")
            tamanho = _ler_int("Introduza o tamanho: ")
            dose = _ler_int("Introduza a dose: ")
            stock_inicial = _ler_int("Introduza o stock inicial: ")
            stock_minimo = _ler_int("Introduza o stock minimo: ")
            #tratamento erro caso nao se encontre codigo medicamento
            break
        if escolha == 'X':
            print("A sair...")
            break
        print("Opção inválida.")



if __name__ == "__main__":
    main()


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
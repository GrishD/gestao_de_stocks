from farmacia import Farmacia


def _ler_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("Entrada invalida. Tente novamente.")


def _mostrar_menu() -> None:
    print("\n=== Menu Farmacia ===")
    print("1. Criar medicamento")
    print("2. Sair")


def main() -> None:
    farmacia_dramce = Farmacia(nome="Farmacia Dramce")
    while True:
        _mostrar_menu()
        escolha = _ler_int("Opcao: ")
        if escolha == 1:
            codigo= _ler_int(" Introduza o código do medicamento: ")
            nome= input(" Introduza o nome do medicamento: ")
            classe= input(" Introduza o classe: ")
            farmacia_dramce.cria_medicamento(codigo, nome, classe)
            break
        if escolha == 2:
            print("A sair...")
            break
        print("Opcao invalida.")



if __name__ == "__main__":
    main()

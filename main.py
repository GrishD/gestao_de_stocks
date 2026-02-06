def _ler_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            print("Entrada invalida. Tente novamente.")


def _mostrar_menu() -> None:
    print("\n=== Menu Farmacia ===")
    print("1. Sair")


def main() -> None:
    while True:
        _mostrar_menu()
        escolha = _ler_int("Opcao: ")
        if escolha == 1:
            print("A sair...")
            break
        print("Opcao invalida.")


if __name__ == "__main__":
    main()

from farmacia import Farmacia
from gestao_medicamentos import CodigoDuplicado


def _mostrar_menu() -> None:
    print("\n=== Menu Farmácia ===")
    print("1. Criar medicamento")
    print("2. Listar medicamentos")
    print("3. Rececionar medicamento do fornecedor")
    print("4. Vender medicamento")
    print("5. Ajustar medicamento")
    print("6. Devolver medicamento ao fornecedor")
    print("7. Devolver venda do cliente")
    print("8. Listar alertas dos medicamentos")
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

def _ler_str(msg: str) -> str:
    while True:
        try:
            return str(input(msg).strip())
        except ValueError:
            print("Entrada invalida. Tente novamente.")

def main() -> None:
    farmacia_dramce = Farmacia(nome="Farmácia Dramce")
    # TODO ler csv
    while True:
        _mostrar_menu()
        escolha = _ler_char("Opção: ").upper()
        if escolha == '1':
            codigo = _ler_int(" Introduza o código do medicamento: ")
            nome = input(" Introduza o nome do medicamento: ")
            dose = _ler_int(" Introduza a dose: ")
            tamanho = _ler_int(" Introduza o tamanho: ")
            stock_inicial = _ler_int(" Introduza o stock inicial: ")
            stock_minimo = _ler_int(" Introduza o stock minimo: ")
            try:
                farmacia_dramce.cria_medicamento(codigo=codigo, nome=nome, dose_mg=dose, tamanho=tamanho, stock_inicial=stock_inicial, stock_minimo=stock_minimo)
            except CodigoDuplicado as e:
                print(e)

        elif escolha == '2':
            for med in farmacia_dramce.medicamentos:
                print(med.codigo, med.nome, med.dose_mg, med.stock_atual)

        elif escolha == '3':
            codigo_fornecedor = _ler_int(" Introduza o código do fornecedor: ")
            codigo_med = _ler_int(" Introduza o código do medicamento: ")
            quantidade_recebida = _ler_int(" Introduza o quantidade a rececionar ")
            farmacia_dramce.receciona_stock(codigo_fornecedor=codigo_fornecedor, codigo=codigo_med, quantidade=quantidade_recebida)

            print("Medicamento rececionado com sucesso")

        elif escolha == '4':
            codigo_med = _ler_int(" Introduza o código do medicamento ")
            quantidade = _ler_int(" Introduza a quantidade: ")
            codigo_cliente = _ler_int(" Introduza o código do cliente: ")
            farmacia_dramce.vende_stock(codigo=codigo_med, quantidade=quantidade, codigo_cliente=codigo_cliente)

            print("Venda registada com sucesso")

        elif escolha == '5':
            codigo_med = _ler_int(" Introduza o código do medicamento ")
            quantidade = _ler_int(" Introduza a quantidade de ajuste: ")
            motivo = _ler_str(" Introduza o motivo: ")
            farmacia_dramce.ajusta_stock(codigo=codigo_med, quantidade=quantidade, motivo=motivo)

            print(f"Ajuste de stock do medicamento {codigo_med} para {quantidade}")

        elif escolha == '6':
            codigo_med = _ler_int(" Introduza o código do medicamento ")
            quantidade = _ler_int(" Introduza a quantidade a devolver: ")
            codigo_fornecedor = _ler_int(" Introduza o código do fornecedor: ")
            farmacia_dramce.devolve_stock_fornecedor(codigo=codigo_med, quantidade=quantidade, codigo_fornecedor=codigo_fornecedor)

            print("Medicamento devolvido ao fornecedor")

        elif escolha == '7':
            codigo_med = _ler_int(" Introduza o código do medicamento ")
            quantidade = _ler_int(" Introduza a quantidade a devolver do cliente: ")
            codigo_cliente = _ler_int(" Introduza o código do cliente: ")
            farmacia_dramce.devolve_venda_cliente(codigo= codigo_med, quantidade=quantidade, codigo_cliente=codigo_cliente)

            print("Venda devolvida com sucesso")

        elif escolha == '8':

            alertas = farmacia_dramce.obtem_alertas()
            if not alertas:
                print("Sem alertas.")
            else:
                print("Medicamentos em alerta:")
                for med in alertas:
                    print(f"- {med.codigo} | {med.nome} | stock {med.stock_atual} | minimo {med.stock_minimo}")


        elif escolha == 'X':
            import pandas as pd
            linhas = []
            for med in farmacia_dramce.medicamentos:
                for mov in med.movimentos:
                    linhas.append({
                        "codigo_medicamento": med.codigo,
                        "nome": med.nome,
                        "tipo": mov.__class__.__name__,
                        "valor": mov.valor,
                        "data": mov.data,
                        "descricao": mov.descricao(),
                        "codigo_cliente": getattr(mov, "codigo_cliente", ""),
                        "codigo_fornecedor": getattr(mov, "codigo_fornecedor", ""),
                        "motivo": getattr(mov, "motivo", ""),
                    })
            df = pd.DataFrame(linhas)
            caminho = _ler_str(" Guardado em 'movimentos.csv' ")
            df.to_csv(caminho, index=False)
            print(f"Movimentos exportados para {caminho}")
            print("A sair...")
        else:
            print(f"Opção inválida: {escolha}")


if __name__ == "__main__":
    main()

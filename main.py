import csv
import os
from datetime import datetime

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from farmacia import Farmacia
from gestao_medicamentos import CodigoDuplicado, MedicamentoInexistente
from model.medicamento import MedicamentoStock
from model.movimento import Compra, Venda, Ajuste, DevFornecedor, DevCliente

_console = Console(width=120)


def _erro(msg: str) -> None:
    _console.print(Text(msg, style="bold red"))


def _sucesso(msg: str) -> None:
    _console.print(Text(msg, style="bold green"))


def _mostrar_menu() -> None:
    linhas = [
        "1. Criar medicamento",
        "2. Listar medicamentos",
        "3. Rececionar medicamento do fornecedor",
        "4. Vender medicamento",
        "5. Ajustar medicamento",
        "6. Devolver medicamento ao fornecedor",
        "7. Devolver venda do cliente",
        "8. Listar alertas dos medicamentos",
        "9. Listar movimentos de um medicamento",
        "X. Sair",
    ]
    texto = Text("\n".join(linhas), style="bold cyan")
    _console.print(Panel(texto, title="Menu Farmácia", border_style="bright_blue"))


def _mostrar_medicamentos(farmacia: Farmacia) -> None:
    if not farmacia.medicamentos:
        _console.print("Sem medicamentos")
        return
    tabela = Table(title="Medicamentos", header_style="bold cyan")
    tabela.add_column("Código", justify="right")
    tabela.add_column("Nome")
    tabela.add_column("Dose (mg)", justify="right")
    tabela.add_column("Tamanho", justify="right")
    tabela.add_column("Stock", justify="right")
    tabela.add_column("Mínimo", justify="right")
    for med in farmacia.medicamentos:
        tabela.add_row(
            str(med.codigo),
            med.nome,
            str(med.dose_mg),
            str(med.tamanho),
            str(med.stock_atual),
            str(med.stock_minimo),
        )
    _console.print(tabela)


def _mostrar_movimentos(med: MedicamentoStock) -> None:
    if not med.movimentos:
        _console.print("Sem movimentos.")
        return
    por_mes = {}
    for mov in med.movimentos:
        chave = mov.data.strftime("%Y-%m")
        por_mes[chave] = por_mes.get(chave, 0) + 1

    total_movs = len(med.movimentos)

    tabela = Table(
        title=f"Movimentos | {med.codigo} - {med.nome}",
        header_style="bold magenta",
        show_lines=False,
        expand=True,
    )
    tabela.add_column("Data", no_wrap=True)
    tabela.add_column("Tipo", no_wrap=True)
    tabela.add_column("Valor", justify="right", no_wrap=True)
    tabela.add_column("Descrição", min_width=30, overflow="fold")
    tabela.add_column("Cliente", justify="right", no_wrap=True)
    tabela.add_column("Fornecedor", justify="right", no_wrap=True)
    tabela.add_column("Mov./mês", justify="right", no_wrap=True)
    tabela.add_column("Tot. movs", justify="right", no_wrap=True)

    for mov in sorted(med.movimentos, key=lambda m: m.data):
        mes = mov.data.strftime("%Y-%m")
        tabela.add_row(
            mov.data.strftime("%Y-%m-%d"),
            mov.__class__.__name__,
            str(mov.valor),
            mov.descricao(),
            str(getattr(mov, "codigo_cliente", "")),
            str(getattr(mov, "codigo_fornecedor", "")),
            str(por_mes[mes]),
            str(total_movs),
        )
    _console.print(tabela)


def _ler_int(msg: str) -> int:
    while True:
        try:
            return int(input(msg).strip())
        except ValueError:
            _erro("Entrada invalida. Tente novamente.")


def _ler_char(msg: str) -> str:
    while True:
        try:
            return str(input(msg).strip())
        except ValueError:
            _erro("Entrada invalida. Tente novamente.")


def _carregar_movimentos(farmacia: Farmacia, caminho: str) -> None:
    if not os.path.exists(caminho):
        return
    with open(caminho, newline="", encoding="utf-8") as f:
        leitor = csv.DictReader(f)
        for linha, row in enumerate(leitor, start=2):
            try:
                codigo = int(row["codigo_medicamento"])
                med = farmacia.obtem_medicamento(codigo)
                if med is None:
                    farmacia.cria_medicamento(
                        codigo=codigo,
                        nome=row["nome"],
                        dose_mg=int(row["dose_mg"]),
                        tamanho=int(row["tamanho"]),
                        stock_inicial=0,
                        stock_minimo=int(row["stock_minimo"]),
                    )
                    med = farmacia.obtem_medicamento(codigo)
                    if med is not None:
                        med.stock_atual = 0
                        med.movimentos = []
                tipo = row["tipo"]
                valor = int(row["valor"])
                data = datetime.fromisoformat(row["data"])
                if tipo == "Compra":
                    med.dar_entrada(Compra(data=data, valor=valor, codigo_fornecedor=int(row["codigo_fornecedor"])))
                elif tipo == "Venda":
                    med.dar_saida(Venda(data=data, valor=valor, codigo_cliente=int(row["codigo_cliente"])))
                elif tipo == "Ajuste":
                    med.ajustar(Ajuste(data=data, valor=valor, motivo=row["motivo"]))
                elif tipo == "DevFornecedor":
                    med.dar_saida(
                        DevFornecedor(data=data, valor=valor, codigo_fornecedor=int(row["codigo_fornecedor"])))
                elif tipo == "DevCliente":
                    med.dar_entrada(DevCliente(data=data, valor=valor, codigo_cliente=int(row["codigo_cliente"])))
                else:
                    _erro(f"Tipo desconhecido na linha {linha}: {tipo}")
            except (KeyError, ValueError) as e:
                _erro(f"Erro em movimentos.csv linha {linha}: {e}")


def _guardar_movimentos(farmacia: Farmacia, caminho: str) -> None:
    linhas = []
    for med in farmacia.medicamentos:
        for mov in med.movimentos:
            linhas.append({
                "codigo_medicamento": med.codigo,
                "nome": med.nome,
                "dose_mg": med.dose_mg,
                "tamanho": med.tamanho,
                "stock_minimo": med.stock_minimo,
                "tipo": mov.__class__.__name__,
                "valor": mov.valor,
                "data": mov.data,
                "descricao": mov.descricao(),
                "codigo_cliente": getattr(mov, "codigo_cliente", ""),
                "codigo_fornecedor": getattr(mov, "codigo_fornecedor", ""),
                "motivo": getattr(mov, "motivo", ""),
            })
    linhas.sort(key=lambda l: l["data"])
    with open(caminho, "w", newline="", encoding="utf-8") as f_mov:
        escritor = csv.DictWriter(
            f_mov,
            fieldnames=[
                "codigo_medicamento",
                "nome",
                "dose_mg",
                "tamanho",
                "stock_minimo",
                "tipo",
                "valor",
                "data",
                "descricao",
                "codigo_cliente",
                "codigo_fornecedor",
                "motivo",
            ],
        )
        escritor.writeheader()
        for linha in linhas:
            escritor.writerow(linha)


def main() -> None:
    farmacia_dramce = Farmacia(nome="Farmácia Dramce")
    _carregar_movimentos(farmacia_dramce, "movimentos.csv")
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
                farmacia_dramce.cria_medicamento(codigo=codigo, nome=nome, dose_mg=dose, tamanho=tamanho,
                                                 stock_inicial=stock_inicial, stock_minimo=stock_minimo)
            except CodigoDuplicado as e:
                _erro(f"Código duplicado: {e.codigo}")

        elif escolha == '2':
            _mostrar_medicamentos(farmacia_dramce)

        elif escolha == '9':
            codigo = _ler_int(" Introduza o código do medicamento: ")
            med = farmacia_dramce.obtem_medicamento(codigo)
            if med is None:
                _erro(f"Medicamento inexistente: {codigo}")
            else:
                _mostrar_movimentos(med)

        elif escolha == '3':
            codigo_fornecedor = _ler_int(" Introduza o código do fornecedor: ")
            codigo_med = _ler_int(" Introduza o código do medicamento: ")
            quantidade_recebida = _ler_int(" Introduza o quantidade a rececionar ")
            try:
                farmacia_dramce.receciona_stock(
                    codigo_fornecedor=codigo_fornecedor, codigo=codigo_med, quantidade=quantidade_recebida)
                _sucesso("Medicamento rececionado com sucesso")
            except MedicamentoInexistente as e:
                _erro(f"Medicamento inexistente: {e.codigo}")

        elif escolha == '4':
            codigo_med = _ler_int(" Introduza o código do medicamento ")
            quantidade = _ler_int(" Introduza a quantidade: ")
            codigo_cliente = _ler_int(" Introduza o código do cliente: ")
            try:
                farmacia_dramce.vende_stock(codigo=codigo_med, quantidade=quantidade, codigo_cliente=codigo_cliente)
                _sucesso("Venda registada com sucesso")
            except MedicamentoInexistente as e:
                _erro(f"Medicamento inexistente: {e.codigo}")

        elif escolha == '5':
            codigo_med = _ler_int(" Introduza o código do medicamento ")
            quantidade = _ler_int(" Introduza a quantidade de ajuste: ")
            motivo = input(" Introduza o motivo: ").strip()
            try:
                farmacia_dramce.ajusta_stock(codigo=codigo_med, quantidade=quantidade, motivo=motivo)
                _sucesso(f"Ajuste de stock do medicamento {codigo_med} para {quantidade}")
            except MedicamentoInexistente as e:
                _erro(f"Medicamento inexistente: {e.codigo}")

        elif escolha == '6':
            codigo_med = _ler_int(" Introduza o código do medicamento ")
            quantidade = _ler_int(" Introduza a quantidade a devolver: ")
            codigo_fornecedor = _ler_int(" Introduza o código do fornecedor: ")
            try:
                farmacia_dramce.devolve_stock_fornecedor(codigo=codigo_med, quantidade=quantidade,
                                                         codigo_fornecedor=codigo_fornecedor)
                _sucesso("Medicamento devolvido ao fornecedor")
            except MedicamentoInexistente as e:
                _erro(f"Medicamento inexistente: {e.codigo}")

        elif escolha == '7':
            codigo_med = _ler_int(" Introduza o código do medicamento ")
            quantidade = _ler_int(" Introduza a quantidade a devolver do cliente: ")
            codigo_cliente = _ler_int(" Introduza o código do cliente: ")
            try:
                farmacia_dramce.devolve_venda_cliente(codigo=codigo_med, quantidade=quantidade,
                                                      codigo_cliente=codigo_cliente)
                _sucesso("Venda devolvida com sucesso")
            except MedicamentoInexistente as e:
                _erro(f"Medicamento inexistente: {e.codigo}")

        elif escolha == '8':
            alertas = farmacia_dramce.obtem_alertas()
            if not alertas:
                _console.print("Sem alertas.")
            else:
                tabela = Table(title="Medicamentos em Alerta", header_style="bold yellow")
                tabela.add_column("Código", justify="right")
                tabela.add_column("Nome")
                tabela.add_column("Stock", justify="right")
                tabela.add_column("Mínimo", justify="right")
                for med in alertas:
                    tabela.add_row(
                        str(med.codigo),
                        med.nome,
                        str(med.stock_atual),
                        str(med.stock_minimo),
                    )
                _console.print(tabela)

        elif escolha == 'X':
            _guardar_movimentos(farmacia_dramce, "movimentos.csv")
            _sucesso("Movimentos exportados para movimentos.csv")
            _sucesso("A sair...")
            break
        else:
            _erro(f"Opção inválida: {escolha}")


if __name__ == "__main__":
    main()

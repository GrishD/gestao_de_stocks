from datetime import datetime
from typing import Callable

from model.medicamento import VarianteStock
from model.movimento import Ajuste


class GestaoVariantes:
    # utilização de duck typing pois esperamos que algo nos dê uma data sem saber como
    # isto permite facilidade de testar este código e não depender diretamente da data do sistema
    # Protocolo informal definido na AF5.1
    def __init__(self, obtem_tempo_atual: Callable[[], datetime]):
        self.obtem_tempo_atual = obtem_tempo_atual
        self.variantes: list[VarianteStock] = []

    def cria_variante(
            self,
            codigo: int,
            nome: str,
            dose_mg: int,
            tamanho: int,
            stock_inicial: int,
            stock_minimo: int
    ):
        if self.obtem_variante(codigo) is not None:
            raise CodigoDuplicado(f"código {codigo} já existe")
        variante = VarianteStock(
            codigo=codigo,
            nome=nome,
            tamanho=tamanho,
            dose_mg=dose_mg,
            stock_atual=stock_inicial,
            stock_minimo=stock_minimo,
        )
        # seria interessante saber o fornecedor inicial...
        # faz ajuste inicial para registar o stock inicial no histórico
        variante.ajustar(Ajuste(data=self.obtem_tempo_atual(), valor=stock_inicial, motivo="Entrada inicial"))
        self.variantes.append(variante)

    def obtem_variante(self, codigo: int):
        for variante in self.variantes:
            if variante.codigo == codigo:
                return variante


class CodigoDuplicado(Exception):
    """Código de variante já existente na farmácia."""

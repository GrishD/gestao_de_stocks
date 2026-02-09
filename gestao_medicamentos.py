from dataclasses import dataclass
from datetime import datetime
from typing import Callable

from model.medicamento import MedicamentoStock
from model.movimento import Ajuste


class GestaoMedicamento:
    # utilização de duck typing pois esperamos que algo nos dê uma data sem saber como
    # isto permite facilidade de testar este código e não depender diretamente da data do sistema
    # Protocolo informal definido na AF5.1
    def __init__(self, obtem_tempo_atual: Callable[[], datetime]):
        self.obtem_tempo_atual = obtem_tempo_atual
        self.medicamentos: list[MedicamentoStock] = []

    def cria_medicamento(
            self,
            codigo: int,
            nome: str,
            dose_mg: int,
            tamanho: int,
            stock_inicial: int,
            stock_minimo: int
    ):
        if self.obtem_medicamento(codigo) is not None:
            raise CodigoDuplicado(codigo)
        medicamento = MedicamentoStock(
            codigo=codigo,
            nome=nome,
            tamanho=tamanho,
            dose_mg=dose_mg,
            stock_atual=stock_inicial,
            stock_minimo=stock_minimo,
        )
        # seria interessante saber o fornecedor inicial...
        # faz ajuste inicial para registar o stock inicial no histórico
        medicamento.ajustar(Ajuste(data=self.obtem_tempo_atual(), valor=stock_inicial, motivo="Entrada inicial"))
        self.medicamentos.append(medicamento)

    def obtem_medicamento(self, codigo: int):
        for medicamento in self.medicamentos:
            if medicamento.codigo == codigo:
                return medicamento
        return None

        # retorna apenas medicamentos em alerta (filtro)

    def obtem_alertas(self):
        alertas = []
        for med in self.medicamentos:
            if med.em_alerta():
                alertas.append(med)
        return alertas


@dataclass
class CodigoDuplicado(Exception):
    """Código de medicamento já existente na farmácia."""
    codigo: int

@dataclass
class MedicamentoInexistente(Exception):
    """Código de medicamento não existe na farmácia."""
    codigo: int
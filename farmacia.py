from dataclasses import dataclass, field
from datetime import datetime
from typing import Callable

from cliente import Cliente
from fornecedor import Fornecedor
from medicamento import VarianteStock, Medicamento
from variante_stock import Compra, Venda, Ajuste, DevFornecedor, DevCliente


@dataclass
class Farmacia:
    nome: str
    # utilização de duck typing pois esperamos que algo nos dê uma data sem saber como
    # isto permite facilidade de testar este código e não depender diretamente da data do sistema
    # Protocolo informal definido na AF5.1
    obtem_tempo_atual: Callable[[], datetime]
    variantes: list[VarianteStock] = field(default_factory=list)

    def cria_variante(
            self,
            medicamento: Medicamento,
            codigo: int,
            tamanho: int,
            dose_mg: int,
            stock_inicial: int,
            stock_minimo: int
    ):
        if self.obtem_variante(codigo) is not None:
            raise CodigoDuplicado(f"código {codigo} já existe")
        variante = VarianteStock(
            medicamento=medicamento,
            codigo=codigo,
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

    def vende_stock(self, codigo: int, quantidade: int, cliente: Cliente):
        v = self.obtem_variante(codigo)
        if v:
            v.dar_saida(Venda(data=self.obtem_tempo_atual(), valor=quantidade, cliente=cliente))

    def receciona_stock(self, codigo: int, quantidade: int, fornecedor: Fornecedor):
        v = self.obtem_variante(codigo)
        if v:
            v.dar_entrada(Compra(data=self.obtem_tempo_atual(), valor=quantidade, fornecedor=fornecedor))

    def ajusta_stock(self, codigo: int, quantidade: int, motivo: str):
        v = self.obtem_variante(codigo)
        if v:
            v.ajustar(Ajuste(data=self.obtem_tempo_atual(), valor=quantidade, motivo=motivo))

    def devolve_stock_fornecedor(self, codigo: int, quantidade: int, fornecedor: Fornecedor):
        v = self.obtem_variante(codigo)
        if v:
            v.dar_saida(DevFornecedor(data=self.obtem_tempo_atual(), valor=quantidade, fornecedor=fornecedor))

    def devolve_venda_cliente(self, codigo: int, quantidade: int, cliente: Cliente):
        v = self.obtem_variante(codigo)
        if v:
            v.dar_entrada(DevCliente(data=self.obtem_tempo_atual(), valor=quantidade, cliente=cliente))

    # retorna apenas variantes em alerta (filtro)
    def obtem_alertas(self):
        alertas = []
        for v in self.variantes:
            if v.em_alerta():
                alertas.append(v)
        return alertas


# TODO: Obter info cliente (produto)
# TODO: procurar cliente por nome
# TODO: Obter info fornecedor (produto)
# TODO: procurar fornecedor por nome
# TODO: procurar variantes stock


class CodigoDuplicado(Exception):
    """Código de variante já existente na farmácia."""

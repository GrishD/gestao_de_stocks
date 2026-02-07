from dataclasses import field, dataclass

import medicamento
from medicamento import Medicamento

@dataclass
class GestaoMedicamento:
    medicamentos: list[Medicamento] = field(default_factory=list)

    def cria_medicamento(
            self,
            codigo: int,
            nome: str,
            classe: str
    ):
        med = Medicamento(
            codigo=codigo,
            nome=nome,
            classe=classe
        )
        self.medicamentos.append(med)


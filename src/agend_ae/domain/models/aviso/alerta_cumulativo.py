from dataclasses import dataclass

from .alerta import Alerta


# ---------------------------
# Classes Externas: Estão modeladas assim enquanto não há desenvolvimento delas.
@dataclass
class Agenda:
    """Classe auxiliar para simular relação, será removida posteriormente."""

    id: int | None
    titulo: str
    limite_acumulo_alerta: int


# ----------------------------


@dataclass(kw_only=True)
class AlertaCumulativo(Alerta):
    """Representa o alerta gerado quando o acúmulo de tarefas vencidas atinge o limite da agenda."""

    agenda: Agenda
    total_tarefas_vencidas: int

    def __post_init__(self) -> None:
        super().__post_init__()
        if self.total_tarefas_vencidas <= 0:
            raise ValueError(
                "O total de tarefas vencidas deve ser maior que zero."
            )
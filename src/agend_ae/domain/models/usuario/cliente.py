from dataclasses import dataclass, field
from datetime import date, datetime

from .usuario import Usuario

# ---------------------------
# Classes Externas
# Modeladas assim devido ao desenvolvimento paralelo
# Permanecerão apenas enquanto a integração não for realizada.


@dataclass(kw_only=True)
class TimestampMixin:
    """Classe auxiliar para simular relação, será removida posteriormente"""

    data_criacao: datetime
    data_atualizacao: datetime | None


@dataclass
class Agenda:
    """Classe auxiliar para simular relação, será removida posteriormente"""


@dataclass
class HCliente:
    """Classe auxiliar para simular relação, será removida posteriormente"""


# ----------------------------


@dataclass(kw_only=True)
class Cliente(Usuario, TimestampMixin):
    """Classe que modela clientes no sistema, aqueles que fazem uso do aplicativo para
    organizar sua rotina.
    """

    data_nascimento: date
    agendas: list[Agenda] = field(default_factory=list)
    historico: HCliente

    @property
    def idade(self) -> int:
        return self.get_idade()

    def get_idade(self) -> int:
        """Função para calcular o atributo derivado idade"""
        hoje = date.today()
        idade = hoje.year - self.data_nascimento.year

        # Subtrai um ano caso o aniversário do cliente ainda não tenha acontecido
        if (hoje.month, hoje.day) < (
            self.data_nascimento.month,
            self.data_nascimento.day,
        ):
            idade -= 1

        return idade

from dataclasses import dataclass, field
from datetime import UTC, datetime


# Sem eq=False, objetos diferentes com as mesmas datas seriam considerados iguais
@dataclass(kw_only=True, eq=False)
class TimestampMixin:
    """Classe que registra as datas de criação e de atualização de um objeto."""

    data_criacao: datetime = field(default_factory=lambda: datetime.now(UTC))
    data_atualizacao: datetime | None = field(default=None)

    def __post_init__(self) -> None:
        self._validar_data("data_criacao", self.data_criacao)

        if self.data_atualizacao is not None:
            self._validar_data("data_atualizacao", self.data_atualizacao)

            if self.data_atualizacao < self.data_criacao:
                raise ValueError(
                    "A data_atualizacao não pode ser anterior à data_criacao"
                )

    def _registrar_atualizacao(self) -> None:
        """Função para registrar o momento atual como a última atualização"""
        self.data_atualizacao = datetime.now(UTC)

    @staticmethod
    def _validar_data(nome_data: str, data: datetime) -> None:
        """Função para validar se a data é um datetime com fuso horário"""
        if not isinstance(data, datetime):
            raise TypeError(
                f"A {nome_data} deve ser um datetime, não {type(data).__name__}"
            )

        # Comparar uma data com fuso e outra sem fuso levanta TypeError
        if data.tzinfo is None:
            raise ValueError(f"A {nome_data} precisa ter fuso horário (use UTC)")

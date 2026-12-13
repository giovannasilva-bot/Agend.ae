from dataclasses import dataclass


@dataclass(frozen=True, kw_only=True)
class HCliente:
    """Representa o histórico de auditoria de um cliente."""

    id: int | None
    cliente_id: int

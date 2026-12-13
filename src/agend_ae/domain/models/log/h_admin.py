from dataclasses import dataclass


@dataclass(frozen=True, kw_only=True)
class HAdmin:
    """Representa o histórico de auditoria de um administrador."""

    id: int | None
    admin_id: int

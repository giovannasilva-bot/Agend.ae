from dataclasses import dataclass

from agend_ae.domain.models.log.log_admin import LogAdmin

from .historico import Historico


@dataclass(kw_only=True)
class HAdmin(Historico[LogAdmin]):
    """Histórico de um Admin, agrupando os logs de auditoria de suas ações.

    É preservado mesmo depois da remoção do Admin, quando `admin_id` passa a nulo.
    """

    admin_id: int | None

    @property
    def admin_existe(self) -> bool:
        """Atributo derivado: indica se o Admin do histórico ainda existe."""
        return self.admin_id is not None
from dataclasses import dataclass

from agend_ae.domain.models.log.log import Log


@dataclass(frozen=True, kw_only=True)
class LogAdmin(Log):
    """Representa um registro de ação realizada por um administrador."""

    id_admin: int
    nivel_acesso_nome: str
    permissao_chave: str
    alvo_id: int

from dataclasses import dataclass


@dataclass(kw_only=True)
class Permissao:
    """Classe que modela as permissões granulares do sistema em relação às ações de Admins"""

    id: int | None
    chave: str
    descricao: str

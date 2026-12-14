from dataclasses import dataclass, field

from .permissao import Permissao


@dataclass(kw_only=True)
class NivelAcesso:
    """Classe que Modela o nível de acesso de um Admin"""

    id: int | None
    nome: str
    permissoes: list[Permissao] = field(default_factory=list)

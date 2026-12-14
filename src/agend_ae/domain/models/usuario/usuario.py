from abc import ABC
from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Usuario(ABC):
    """Classe abstrata para modelar Usuarios no sistema."""

    id: int | None = field(default=None)
    email: str
    nome: str
    imagem_perfil: str | None = field(default=None)
    senha_hash: str = field(repr=False)
    ativo: bool = field(default=True)

    def __post_init__(self) -> None:
        if type(self) is Usuario:
            raise TypeError("Usuario é abstrata e não pode ser instanciada")

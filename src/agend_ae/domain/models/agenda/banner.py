import re
from abc import ABC
from typing import Final


class Banner(ABC):
    """Classe abstrata para modelar os atributos visuais herdados por Agenda, Quadro e
    Tarefa. Título, descrição e capa são guardados sem espaços nas pontas, e descrição
    e capa vazias são guardadas como None.
    """

    # Limites de tamanho combinados com a equipe para título e descrição
    TITULO_MAX: Final[int] = 100
    DESCRICAO_MAX: Final[int] = 500

    def __init__(
        self,
        *,
        titulo: str,
        descricao: str | None = None,
        cor: str,
        imagem_capa: str | None = None,
    ) -> None:
        if type(self) is Banner:
            raise TypeError("Banner é abstrata e não pode ser instanciada")

        # Atribui pelos setters para que as validações também valham na criação
        self.titulo = titulo
        self.descricao = descricao
        self.cor = cor
        self.imagem_capa = imagem_capa

    @property
    def titulo(self) -> str:
        return self._titulo

    @titulo.setter
    def titulo(self, novo_titulo: str) -> None:
        self._titulo = self._normalizar_titulo(novo_titulo)

    @property
    def descricao(self) -> str | None:
        return self._descricao

    @descricao.setter
    def descricao(self, nova_descricao: str | None) -> None:
        self._descricao = self._normalizar_descricao(nova_descricao)

    @property
    def cor(self) -> str:
        return self._cor

    @cor.setter
    def cor(self, nova_cor: str) -> None:
        self._cor = self._normalizar_cor(nova_cor)

    @property
    def imagem_capa(self) -> str | None:
        return self._imagem_capa

    @imagem_capa.setter
    def imagem_capa(self, nova_imagem_capa: str | None) -> None:
        self._imagem_capa = self._normalizar_imagem_capa(nova_imagem_capa)

    def atualizar_banner(
        self, *, titulo: str, descricao: str | None, cor: str, imagem_capa: str | None
    ) -> None:
        """Função para substituir os quatro atributos visuais de uma só vez"""
        # Valida todos os valores antes de alterar qualquer atributo, para que um novo_titulo
        # inválido não deixe o banner com parte dos dados novos e parte dos antigos
        novo_titulo = self._normalizar_titulo(titulo)
        nova_descricao = self._normalizar_descricao(descricao)
        nova_cor = self._normalizar_cor(cor)
        nova_imagem_capa = self._normalizar_imagem_capa(imagem_capa)

        self._titulo = novo_titulo
        self._descricao = nova_descricao
        self._cor = nova_cor
        self._imagem_capa = nova_imagem_capa

    @staticmethod
    def validar_cor_hex(cor: str) -> bool:
        """Função para verificar se a cor está no formato hexadecimal #RRGGBB"""
        # fullmatch exige que o texto inteiro siga o padrão, sem sobras no fim
        return re.fullmatch(r"#[0-9A-Fa-f]{6}", cor) is not None

    def _normalizar_titulo(self, novo_titulo: str) -> str:
        """Função para validar o título e devolvê-lo sem espaços nas pontas"""
        novo_titulo_limpo = novo_titulo.strip()

        if not novo_titulo_limpo:
            raise ValueError("O título não pode ficar em branco")

        if len(novo_titulo_limpo) > self.TITULO_MAX:
            raise ValueError(
                f"O título deve ter no máximo {self.TITULO_MAX} caracteres"
            )

        return novo_titulo_limpo

    def _normalizar_descricao(self, nova_descricao: str | None) -> str | None:
        """Função para validar a descrição e devolvê-la sem espaços nas pontas"""
        if nova_descricao is None:
            return None

        nova_descricao_limpa = nova_descricao.strip()

        if len(nova_descricao_limpa) > self.DESCRICAO_MAX:
            raise ValueError(
                f"A descrição deve ter no máximo {self.DESCRICAO_MAX} caracteres"
            )

        # Descrição só com espaços é tratada como ausência de descrição
        return nova_descricao_limpa or None

    def _normalizar_cor(self, nova_cor: str) -> str:
        """Função para validar a cor no formato hexadecimal #RRGGBB"""
        if not self.validar_cor_hex(nova_cor):
            raise ValueError(
                f"A cor {nova_cor!r} não está no formato hexadecimal #RRGGBB"
            )

        return nova_cor

    @staticmethod
    def _normalizar_imagem_capa(nova_imagem_capa: str | None) -> str | None:
        """Função para devolver a capa sem espaços nas pontas, ou None se vazia"""
        if nova_imagem_capa is None:
            return None

        # Capa só com espaços é tratada como ausência de capa
        return nova_imagem_capa.strip() or None

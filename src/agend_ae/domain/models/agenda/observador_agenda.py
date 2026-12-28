from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .agenda import Agenda


class ObservadorAgenda(ABC):
    """Classe abstrata para modelar os observadores da Agenda (padrão Observer)."""

    @abstractmethod
    def notificar_acumulo(self, agenda: Agenda, qtd_vencidas: int) -> None:
        """Função para reagir ao acúmulo de tarefas vencidas detectado na agenda"""

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class PersonList:
    """Lista de personas"""
    persons: List['Person']
    
    @property
    def total(self) -> int:
        return len(self.persons)


@dataclass(frozen=True)
class GenerationParams:
    """Parámetros para generar personas"""
    quantity: int

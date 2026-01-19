from abc import ABC, abstractmethod
from backend.domain.models import GenerationParams, PersonList


class IPersonGeneratorPort(ABC):
    """Interfaz para generar personas"""
    
    @abstractmethod
    async def generate_persons(self, params: GenerationParams) -> PersonList:
        pass

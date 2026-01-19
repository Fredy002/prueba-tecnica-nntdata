from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Person:
    """Representa una persona"""
    name: str
    gender: str
    location: str
    email: str
    birth_date: datetime
    photo: str
    
    def get_formatted_date(self) -> str:
        """Retorna fecha en formato DD/MM/YYYY"""
        return self.birth_date.strftime('%d/%m/%Y')

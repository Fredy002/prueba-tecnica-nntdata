from pydantic import BaseModel
from typing import List


class PersonDTO(BaseModel):
    nombre: str
    genero: str
    ubicacion: str
    correo_electronico: str
    fecha_nacimiento: str
    fotografia: str


class PersonListDTO(BaseModel):
    personas: List[PersonDTO]
    total: int


class HealthDTO(BaseModel):
    status: str
    service: str
    version: str


class MessagesDTO(BaseModel):
    ERROR_CANTIDAD_RANGO: str
    ERROR_SERVICIO: str
    ERROR_INTERNO: str
    ERROR_API: str

from backend.domain.entities import Person
from backend.domain.models import PersonList
from backend.presentation.dtos import PersonDTO, PersonListDTO


def to_dto(person: Person) -> PersonDTO:
    """Person a DTO"""
    return PersonDTO(
        nombre=person.name,
        genero=person.gender,
        ubicacion=person.location,
        correo_electronico=person.email,
        fecha_nacimiento=person.get_formatted_date(),
        fotografia=person.photo
    )


def list_to_dto(person_list: PersonList) -> PersonListDTO:
    """PersonList a DTO"""
    return PersonListDTO(
        personas=[to_dto(p) for p in person_list.persons],
        total=person_list.total
    )

from fastapi import APIRouter, HTTPException, Query, Depends
from backend.application.service import GeneratePersonsService
from backend.presentation.dtos import PersonListDTO, MessagesDTO
from backend.presentation.mappers import list_to_dto
from backend.domain.exceptions import InvalidParamsException, PersonGeneratorException
from backend.config import Config
from backend.messages import Messages


router = APIRouter(prefix="/api", tags=["Personas"])
_service = None


def get_service() -> GeneratePersonsService:
    return _service


@router.get("/messages", response_model=MessagesDTO)
async def get_messages() -> MessagesDTO:
    """Obtiene los mensajes de validación y error del sistema"""
    return MessagesDTO(
        ERROR_CANTIDAD_RANGO=Messages.ERROR_CANTIDAD_RANGO,
        ERROR_SERVICIO="Service error: {error}",
        ERROR_INTERNO="Internal error: {error}",
        ERROR_API="Error fetching data"
    )


@router.get("/personas", response_model=PersonListDTO)
async def get_persons(
    cantidad: int = Query(default=Config.DEFAULT_PERSONAS, ge=Config.MIN_PERSONAS, le=Config.MAX_PERSONAS),
    service: GeneratePersonsService = Depends(get_service)
) -> PersonListDTO:
    """Obtiene lista de personas"""
    try:
        person_list = await service.execute(cantidad)
        return list_to_dto(person_list)
    except InvalidParamsException as e:
        raise HTTPException(status_code=400, detail=str(e))
    except PersonGeneratorException as e:
        raise HTTPException(status_code=503, detail=Messages.ERROR_SERVICIO.format(error=str(e)))
    except Exception as e:
        raise HTTPException(status_code=500, detail=Messages.ERROR_INTERNO.format(error=str(e)))

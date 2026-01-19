from backend.domain.ports import IPersonGeneratorPort
from backend.domain.models import GenerationParams, PersonList
from backend.domain.exceptions import PersonGeneratorException, InvalidParamsException
from backend.config import Config
from backend.messages import Messages


class GeneratePersonsService:
    """Servicio para generar personas"""
    
    def __init__(self, generator_port: IPersonGeneratorPort):
        self._generator = generator_port
    
    async def execute(self, quantity: int = None) -> PersonList:
        """Ejecuta la generación de personas"""
        try:
            if quantity is None:
                quantity = Config.DEFAULT_PERSONAS
            
            if quantity < Config.MIN_PERSONAS or quantity > Config.MAX_PERSONAS:
                raise ValueError(Messages.ERROR_CANTIDAD_RANGO)
            
            params = GenerationParams(quantity=quantity)
            return await self._generator.generate_persons(params)
            
        except ValueError as e:
            raise InvalidParamsException(Messages.ERROR_PARAMETROS_INVALIDOS.format(error=str(e)))
        except PersonGeneratorException:
            raise
        except Exception as e:
            raise PersonGeneratorException(Messages.ERROR_INESPERADO.format(error=str(e)))

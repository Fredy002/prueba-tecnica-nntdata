import httpx
from datetime import datetime
from backend.domain.ports import IPersonGeneratorPort
from backend.domain.entities import Person
from backend.domain.models import GenerationParams, PersonList
from backend.domain.exceptions import PersonGeneratorException
from backend.config import Config
from backend.messages import Messages


class RandomUserAPIAdapter(IPersonGeneratorPort):
    """Adaptador para randomuser.me"""
    
    def __init__(self):
        self._base_url = Config.RANDOMUSER_API_URL
        self._timeout = Config.RANDOMUSER_API_TIMEOUT
    
    async def generate_persons(self, params: GenerationParams) -> PersonList:
        """Genera personas desde la API"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    self._base_url,
                    params={"results": params.quantity},
                    timeout=self._timeout
                )
                response.raise_for_status()
                data = response.json()
            
            if "error" in data:
                raise PersonGeneratorException(Messages.ERROR_API_EXTERNA.format(error=data['error']))
            
            persons = [self._parse(user) for user in data['results']]
            return PersonList(persons=persons)
            
        except httpx.TimeoutException:
            raise PersonGeneratorException(Messages.ERROR_TIMEOUT)
        except httpx.HTTPError as e:
            raise PersonGeneratorException(Messages.ERROR_HTTP.format(error=str(e)))
        except Exception as e:
            if isinstance(e, PersonGeneratorException):
                raise
            raise PersonGeneratorException(Messages.ERROR_INESPERADO.format(error=str(e)))
    
    def _parse(self, data: dict) -> Person:
        """Parsea datos de la API"""
        name = f"{data['name']['first']} {data['name']['last']}"
        location = f"{data['location']['city']}, {data['location']['state']}, {data['location']['country']}"
        date_str = data['dob']['date']
        birth_date = datetime.fromisoformat(date_str.replace('Z', '+00:00'))
        
        return Person(
            name=name,
            gender=data['gender'],
            location=location,
            email=data['email'],
            birth_date=birth_date,
            photo=data['picture']['large']
        )

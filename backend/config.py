class Config:
    # App
    APP_NAME = "Generador de Personas API"
    APP_VERSION = "2.0.0"
    APP_DESCRIPTION = "API REST que genera listas de personas aleatorias"
    
    # API Externa
    RANDOMUSER_API_URL = "https://randomuser.me/api/"
    RANDOMUSER_API_TIMEOUT = 10.0
    
    # Límites
    MIN_PERSONAS = 1
    MAX_PERSONAS = 100
    DEFAULT_PERSONAS = 10
    
    # Server
    SERVER_HOST = "0.0.0.0"
    SERVER_PORT = 8000
    SERVER_RELOAD = True

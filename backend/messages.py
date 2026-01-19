class Messages:
    # Mensajes de inicialización
    INIT_SUCCESS = "✅ Servicio de generación de personas inicializado"
    INIT_CLOSING = "🔄 Cerrando aplicación..."
    
    # Mensajes de validación
    ERROR_NOMBRE_VACIO = "El nombre no puede estar vacío"
    ERROR_EMAIL_VACIO = "El correo electrónico no puede estar vacío"
    ERROR_GENERO_INVALIDO = "El género debe ser 'male' o 'female'"
    ERROR_CANTIDAD_MIN = "La cantidad debe ser al menos 1"
    ERROR_CANTIDAD_MAX = "La cantidad no puede exceder 100"
    ERROR_CANTIDAD_RANGO = "La cantidad debe estar entre 1 y 100"
    
    # Mensajes de error
    ERROR_API_EXTERNA = "Error de la API: {error}"
    ERROR_TIMEOUT = "Timeout al conectar con el servicio de generación"
    ERROR_HTTP = "Error HTTP: {error}"
    ERROR_FORMATO_RESPUESTA = "Formato de respuesta inválido: {error}"
    ERROR_INESPERADO = "Error inesperado: {error}"
    ERROR_PARAMETROS_INVALIDOS = "Parámetros inválidos: {error}"
    ERROR_SERVICIO = "Error del servicio: {error}"
    ERROR_INTERNO = "Error interno: {error}"
    
    # Mensajes de Health Check
    HEALTH_STATUS = "healthy"
    
    # Mensajes informativos
    INFO_GENERANDO_PERSONAS = "Generando {cantidad} personas..."
    INFO_PERSONAS_GENERADAS = "{cantidad} personas generadas exitosamente"

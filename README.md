# 👥 Generador de Personas - NTT DATA

## 📋 Descripción del Proyecto

Desarrollé un servicio que genera una lista de personas aleatorias con los siguientes datos:
- **Nombre completo**
- **Género**
- **Ubicación**
- **Correo electrónico**
- **Fecha de nacimiento**
- **Fotografía**

Para la generación de los datos utilicé la API externa [Random User Generator](https://randomuser.me/documentation).

## 🎯 Enfoque Técnico Seleccionado

**Enfoque Back-end**: Elegí este enfoque priorizando la construcción de una API RESTful robusta y bien estructurada, con un front-end mínimo para demostrar el consumo de la API. Escribí, documenté y probé la API como si fuera a ser utilizada por otros servicios.

### Arquitectura

Dividí la arquitectura en:
- **Back-end**: API RESTful que desarrollé con FastAPI
- **Front-end**: Aplicación de página única (SPA) minimalista para consumir la API

## 🏗️ Arquitectura Hexagonal (Backend)

Implementé una **arquitectura hexagonal** (también conocida como Ports & Adapters) en el backend, la cual me proporcionó múltiples ventajas.

### ✅ Por qué elegí esta arquitectura:

1. **Separación de responsabilidades**: Cada capa tiene una función específica y bien definida, lo que facilita el mantenimiento
2. **Escalabilidad**: Puedo agregar nuevas funcionalidades sin afectar el código existente
3. **Mantenibilidad**: Organicé el código de manera clara y estructurada
4. **Testabilidad**: Desacoplé las capas para facilitar las pruebas unitarias
5. **Flexibilidad**: Puedo cambiar proveedores externos (API, base de datos) sin modificar la lógica de negocio
6. **Independencia del framework**: La lógica de negocio no depende de FastAPI

### 📁 Estructura de Capas que Implementé

```
backend/
├── domain/              # Núcleo del negocio (independiente de infraestructura)
│   ├── entities.py      # Entidades del dominio que definí
│   ├── models.py        # Modelos de dominio
│   ├── ports.py         # Interfaces (contratos) que establecí
│   └── exceptions.py    # Excepciones personalizadas del dominio
├── application/         # Casos de uso y lógica de aplicación
│   └── service.py       # Servicios de aplicación que implementé
├── infrastructure/      # Adaptadores externos
│   └── adapter.py       # Implementación de puertos (consumo de API externa)
├── presentation/        # Capa de presentación (API REST)
│   ├── controller.py    # Endpoints y controladores
│   ├── dtos.py          # Data Transfer Objects
│   └── mappers.py       # Transformadores de datos entre capas
├── config.py            # Configuración centralizada
├── messages.py          # Mensajes del sistema
└── main.py              # Punto de entrada de la aplicación
```

## 🚀 Tecnologías que Utilicé

### Backend
- **FastAPI**: Elegí este framework web moderno y de alto rendimiento para construir la API
- **Pydantic**: Lo usé para validación de datos y serialización
- **httpx**: Cliente HTTP asíncrono que implementé para consumir APIs externas
- **Uvicorn**: Servidor ASGI de alto rendimiento

### Frontend
- **HTML5**: Estructura semántica
- **CSS3**: Estilos y diseño responsivo
- **JavaScript (ES6+)**: Implementé el consumo de API mediante Fetch API

## 📦 Instalación y Configuración

### Requisitos Previos
- Python 3.8+
- pip

### Instalación

1. **Clonar el repositorio**
```bash
git clone <repository-url>
cd prueba_tecnica
```

2. **Instalar dependencias**
```bash
pip install -r backend/requirements.txt
```

## ▶️ Ejecución

### Iniciar el servidor

```bash
python -m backend.main
```

El servidor estará disponible en: `http://localhost:8000`

### Endpoints que Desarrollé

#### 1. Obtener Personas
```http
GET /api/personas?cantidad=10
```

**Parámetros de consulta:**
- `cantidad` (opcional): Número de personas a generar (min: 1, max: 100, default: 10)

**Respuesta exitosa (200):**
```json
{
  "personas": [
    {
      "nombre": "John Doe",
      "genero": "male",
      "ubicacion": "New York, USA",
      "correo_electronico": "john.doe@example.com",
      "fecha_nacimiento": "1990-01-01",
      "fotografia": "https://randomuser.me/api/portraits/men/1.jpg"
    }
  ],
  "total": 1
}
```

#### 2. Health Check
```http
GET /api/health
```

**Respuesta (200):**
```json
{
  "status": "healthy",
  "service": "Generador de Personas API",
  "version": "1.0.0"
}
```

#### 3. Obtener Mensajes del Sistema
```http
GET /api/messages
```

**Respuesta (200):**
```json
{
  "ERROR_CANTIDAD_RANGO": "La cantidad debe estar entre 1 y 100",
  "ERROR_SERVICIO": "Service error: {error}",
  "ERROR_INTERNO": "Internal error: {error}",
  "ERROR_API": "Error fetching data"
}
```

#### 4. Interfaz Web
```http
GET /
```

Sirve la aplicación web frontend.

## 🔧 Configuración que Implementé

Centralicé la configuración en `backend/config.py`:

```python
class Config:
    APP_NAME = "Generador de Personas API"
    APP_VERSION = "1.0.0"
    SERVER_HOST = "0.0.0.0"
    SERVER_PORT = 8000
    DEFAULT_PERSONAS = 10
    MIN_PERSONAS = 1
    MAX_PERSONAS = 100
    RANDOM_USER_API_URL = "https://randomuser.me/api/"
```

## 🧪 Flujo de Datos que Diseñé

1. **Cliente** realiza petición HTTP a `/api/personas?cantidad=10`
2. **Controller** recibe la petición y valida parámetros usando Pydantic
3. **Service** (capa de aplicación) ejecuta la lógica de negocio
4. **Adapter** (infraestructura) consume la API externa de Random User
5. **Mapper** transforma los datos al formato del dominio
6. **Controller** retorna la respuesta JSON al cliente

## 📝 Características que Implementé

- ✅ API RESTful con FastAPI
- ✅ Arquitectura hexagonal con separación clara de capas
- ✅ Validación de parámetros con Pydantic
- ✅ Manejo centralizado de errores
- ✅ Endpoint para exponer mensajes del sistema
- ✅ Health check endpoint
- ✅ Frontend minimalista para consumo de API
- ✅ Documentación automática con Swagger UI
- ✅ Cliente HTTP asíncrono para mejor rendimiento
- ✅ Configuración centralizada

## 📚 Documentación Interactiva

Implementé documentación automática con FastAPI:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🎨 Frontend Minimalista que Desarrollé

Creé un frontend de página única que:
- Consume únicamente la API del backend mediante JavaScript
- No incluye lógica de renderizado ni diseño en el JavaScript
- Implementé las funciones: `getPersons()`, `checkHealth()`, `loadMessages()`
- Los mensajes de error y validación se obtienen directamente desde el backend

## 🛡️ Manejo de Errores que Implementé

Diseñé un sistema que maneja diferentes tipos de errores:
- **400 Bad Request**: Parámetros inválidos
- **503 Service Unavailable**: Error en el servicio externo
- **500 Internal Server Error**: Error interno del servidor

## 💡 Mi Experiencia con las Tecnologías

**Python con FastAPI (Nivel Avanzado)**: Aproveché mi experiencia avanzada en Python y FastAPI para:
- Implementar una arquitectura hexagonal robusta y escalable
- Utilizar programación asíncrona para optimizar el rendimiento
- Aplicar principios SOLID en todo el código
- Gestionar dependencias con inyección de dependencias de FastAPI
- Crear validaciones complejas con Pydantic
- Estructurar el proyecto siguiendo las mejores prácticas de desarrollo de software

Esta arquitectura me permitió crear un código limpio, mantenible y preparado para crecer con nuevas funcionalidades.

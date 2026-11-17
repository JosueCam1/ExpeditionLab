# ExpeditionLab

API REST para consultar giras universitarias, registrar usuarios, iniciar sesión y administrar giras favoritas. Está construida con FastAPI, SQLModel y SQLite.

## Requisitos

- Python 3.10 o superior
- `pip`

## Instalación

Desde la carpeta `backend`:

```bash
python -m venv .venv
```

Activa el entorno virtual:

```bash
# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

Instala las dependencias:

```bash
pip install -r requirements.txt
```

## Base de datos

La API crea las tablas SQLite al iniciar. La base de datos se llama `giras.db` y se crea en el directorio de trabajo desde el que se ejecuta la aplicación.

Para cargar los datos de ejemplo de las giras, ejecuta una sola vez desde `backend`:

```bash
python seed_data.py
```

El script inserta las giras de ejemplo solo cuando todavía no hay ninguna gira en la base de datos.

## Ejecutar la API

Desde `backend`:

```bash
uvicorn main:app --reload
```

La API estará disponible en `http://127.0.0.1:8000`. La documentación interactiva de FastAPI está en:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

## Configuración

La aplicación reconoce estas variables de entorno:

| Variable | Descripción | Valor predeterminado |
| --- | --- | --- |
| `SECRET_KEY` | Clave para firmar los tokens JWT | `mi-clave-secreta-giras-univ-2024` |
| `ALGORITHM` | Algoritmo JWT | `HS256` |
| `FRONTEND_URL` | Origen adicional permitido por CORS | `https://tusitio.onrender.com` |

Para un uso real, configura una `SECRET_KEY` propia y segura. `FRONTEND_URL` debe ser el origen completo de la aplicación cliente. En desarrollo, CORS permite además `http://localhost:5500` y `http://127.0.0.1:5500`.

## Rutas principales

| Método | Ruta | Descripción |
| --- | --- | --- |
| `GET` | `/` | Estado e información básica de la API |
| `GET` | `/health` | Comprobación de estado |
| `POST` | `/usuarios/registro` | Registra un usuario; requiere `email`, `username` y `password` |
| `GET` | `/usuarios/{usuario_id}` | Consulta un usuario por ID |
| `POST` | `/auth/login` | Inicia sesión con `email` y `password`, y devuelve un token JWT |
| `POST` | `/auth/verificar` | Valida el token enviado como `Bearer` |
| `GET` | `/giras/` | Lista las giras |
| `GET` | `/giras/{gira_id}` | Consulta una gira por ID |
| `GET` | `/giras/slug/{slug}` | Consulta una gira por slug |
| `POST` | `/favoritos/usuario/{usuario_id}/gira/{gira_id}` | Guarda una gira como favorita |
| `GET` | `/favoritos/usuario/{usuario_id}` | Lista las giras favoritas de un usuario |
| `DELETE` | `/favoritos/{favorito_id}` | Elimina un favorito por ID |

### Ejemplos

Registro:

```json
{
  "email": "persona@example.com",
  "username": "persona",
  "password": "una-clave-segura"
}
```

Inicio de sesión:

```json
{
  "email": "persona@example.com",
  "password": "una-clave-segura"
}
```

`/auth/login` devuelve un token. Para verificarlo, envía una solicitud a `/auth/verificar` con el encabezado:

```text
Authorization: Bearer <token>
```

## Estructura del proyecto

```text
backend/
├── app/routers/       # Rutas de usuarios, autenticación, giras y favoritos
├── db.py              # Motor SQLite, sesiones y creación de tablas
├── main.py            # Aplicación FastAPI y configuración CORS
├── models.py          # Modelos y esquemas SQLModel
├── requirements.txt   # Dependencias de Python
└── seed_data.py       # Datos de ejemplo para las giras
```

## Tecnologías

- FastAPI y Uvicorn
- SQLModel y SQLite
- bcrypt para el hash de contraseñas
- JWT (`python-jose`) para tokens de autenticación
- `python-dotenv` para cargar variables de entorno desde `.env`

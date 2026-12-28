#  GastoFlash — Control de Gastos Personales

Aplicación web **full stack** (mobile-first) para registrar, consultar y administrar gastos personales en tiempo real, con autenticación segura mediante JWT y persistencia en la nube.

## Demo en vivo

- **Frontend (Netlify):** [https://gastoflash-fdl7.netlify.app](https://gastoflash-fdl7.netlify.app)
- **Backend API (Render):** [https://gastoflash-api.onrender.com](https://gastoflash-api.onrender.com)
- **Documentación interactiva (Swagger UI):** [https://gastoflash-api.onrender.com/docs](https://gastoflash-api.onrender.com/docs)

> *Nota:* El backend está alojado en el plan gratuito de Render; la primera petición tras inactividad puede tardar ~50 segundos en despertar.

## 🛠️ Stack Técnico

- **Frontend:** HTML5, CSS3, JavaScript (Vanilla), `fetch` API, `URLSearchParams`, `localStorage`
- **Backend:** Python, FastAPI, SQLAlchemy ORM, Pydantic, Uvicorn
- **Base de datos:** PostgreSQL alojado en Neon
- **Autenticación:** OAuth2 con tokens JWT (HS256)
- **Despliegue:** GitHub, Render (API), Netlify (Frontend)

##  Características principales

- Registro e inicio de sesión de usuarios con contraseñas protegidas y tokens JWT.
- CRUD completo de gastos personales (crear, listar y eliminar gastos asociados a cada usuario).
- Validación de datos en backend con esquemas de Pydantic.
- Conexión estable a PostgreSQL serverless con `pool_pre_ping=True`.
- Interfaz minimalista pensada para uso rápido desde móvil y escritorio.

## Estructura del proyecto

```text
GastoFlash/
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   │   ├── auth.py
│   │   │   └── expenses.py
│   │   ├── auth.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   └── schemas.py
│   └── requirements.txt
└── frontend/
    ├── app.js
    ├── dollar.png
    ├── index.html
    ├── login.html
    └── styles.css


# Próximas mejoras

- Edición de gastos existentes y filtros por categoría o fecha.
- Visualización de resumen mensual con gráficas.
- Migraciones de base de datos con Alembic.

Desarrollado por Paco Ruiz — GitHub
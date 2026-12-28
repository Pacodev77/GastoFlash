# Este sera mi conexión con la base de datos. 

import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Leemos los archivos
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise ValueError("La DATABASE_URL no está en el archivo .env")

# Creamos el motor. 
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True
)

# Fábrica de Sesiones
SessionLocal = sessionmaker(autocommit= False, autoflush=False, bind=engine)

Base = declarative_base()

# Creamos la función de la BD
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

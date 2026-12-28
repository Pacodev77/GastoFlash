# Creamos los planos de nuestra app.
# models.py

from sqlalchemy import Integer, Column, String, ForeignKey, Float, Date
from .database import Base

# Creamos la tabla usuario
class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)

class Expense(Base):

    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    monto = Column(Float, nullable=False )
    categoria = Column(String, nullable=False)
    descripcion = Column(String, nullable=True) # Cambiamos a True porque puede ser opcional.
    fecha = Column(Date, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
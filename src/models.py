from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Integer, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

db = SQLAlchemy()

# Tabla de asociación para favoritos de planetas (User <-> Planet)
class FavoritePlanet(db.Model):
    __tablename__ = 'favorite_planet'
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('user.id'), primary_key=True)
    planet_id: Mapped[int] = mapped_column(Integer, ForeignKey('planet.id'), primary_key=True)

    def serialize(self):
        return {
            "user_id": self.user_id,
            "planet_id": self.planet_id
        }

# Tabla de asociación para favoritos de personajes (User <-> Character)
class FavoriteCharacter(db.Model):
    __tablename__ = 'favorite_character'
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey('user.id'), primary_key=True)
    character_id: Mapped[int] = mapped_column(Integer, ForeignKey('character.id'), primary_key=True)

    def serialize(self):
        return {
            "user_id": self.user_id,
            "character_id": self.character_id
        }

# Tabla User
class User(db.Model):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)  # Aumentado para hash seguro
    first_name: Mapped[str] = mapped_column(String(50), nullable=True)
    last_name: Mapped[str] = mapped_column(String(50), nullable=True)
    subscription_date: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True)

    # Relaciones
    favorite_planets = relationship('Planet', secondary='favorite_planet', back_populates='favorited_by')
    favorite_characters = relationship('Character', secondary='favorite_character', back_populates='favorited_by')

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "subscription_date": self.subscription_date.isoformat(),
            "is_active": self.is_active
        }

# Tabla Planet
class Planet(db.Model):
    __tablename__ = 'planet'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    climate: Mapped[str] = mapped_column(String(50), nullable=True)
    terrain: Mapped[str] = mapped_column(String(50), nullable=True)
    population: Mapped[int] = mapped_column(Integer, nullable=True)

    # Relación con usuarios que tienen este planeta como favorito
    favorited_by = relationship('User', secondary='favorite_planet', back_populates='favorite_planets')
    # Relación con personajes cuyo mundo natal es este planeta
    characters = relationship('Character', back_populates='homeworld')

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "climate": self.climate,
            "terrain": self.terrain,
            "population": self.population
        }

# Tabla Character
class Character(db.Model):
    __tablename__ = 'character'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    species: Mapped[str] = mapped_column(String(50), nullable=True)
    homeworld_id: Mapped[int] = mapped_column(Integer, ForeignKey('planet.id'), nullable=True)

    # Relación con el planeta natal
    homeworld = relationship('Planet', back_populates='characters')
    # Relación con usuarios que tienen este personaje como favorito
    favorited_by = relationship('User', secondary='favorite_character', back_populates='favorite_characters')

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "species": self.species,
            "homeworld_id": self.homeworld_id
        }
    
    
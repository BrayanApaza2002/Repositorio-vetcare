
import os
from pathlib import Path
from dotenv import load_dotenv

# Cargar variables del archivo .env
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent

# Crear la carpeta instance si todavía no existe.
INSTANCE_DIR = BASE_DIR / "instance"
INSTANCE_DIR.mkdir(parents=True, exist_ok=True)

# Ruta de la base de datos local.
DATABASE_PATH = INSTANCE_DIR / "vetcare.db"


class Config:
    """Configuración general del sistema."""

    SECRET_KEY = os.getenv(
        "SECRET_KEY",
        "clave-temporal-vetcare"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
    WTF_CSRF_ENABLED = True

    # Configuración del correo electrónico (Gmail SMTP)
    MAIL_SERVER = os.getenv("MAIL_SERVER", "smtp.gmail.com")
    MAIL_PORT = int(os.getenv("MAIL_PORT", 587))

    MAIL_USE_TLS = os.getenv(
        "MAIL_USE_TLS",
        "True"
    ).lower() == "true"

    MAIL_USE_SSL = False

    MAIL_USERNAME = os.getenv("MAIL_USERNAME")
    MAIL_PASSWORD = os.getenv("MAIL_PASSWORD")

    MAIL_DEFAULT_SENDER = os.getenv(
        "MAIL_DEFAULT_SENDER",
        MAIL_USERNAME
    )


class DevelopmentConfig(Config):
    """Configuración para desarrollo."""

    DEBUG = True

    SQLALCHEMY_DATABASE_URI = (
        "sqlite:///" + DATABASE_PATH.as_posix()
    )


class ProductionConfig(Config):
    """Configuración para producción."""

    DEBUG = False

    SECRET_KEY = os.getenv("SECRET_KEY")

    
    # Utilizar PostgreSQL si existe DATABASE_URL.
    # Usar el controlador psycopg 3.
    DATABASE_URL = os.getenv("DATABASE_URL")

    if DATABASE_URL:
        if DATABASE_URL.startswith("postgres://"):
            DATABASE_URL = DATABASE_URL.replace(
                "postgres://",
                "postgresql+psycopg://",
                1
            )
        elif DATABASE_URL.startswith("postgresql://"):
            DATABASE_URL = DATABASE_URL.replace(
                "postgresql://",
                "postgresql+psycopg://",
                1
            )

        SQLALCHEMY_DATABASE_URI = DATABASE_URL
    else:
        SQLALCHEMY_DATABASE_URI = (
            "sqlite:///" + DATABASE_PATH.as_posix()
        )



class TestingConfig(Config):
    """Configuración para pruebas."""

    TESTING = True
    WTF_CSRF_ENABLED = False
    SQLALCHEMY_DATABASE_URI = "sqlite://"


# Diccionario de configuraciones
config = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig
}


class ProductionConfig(Config):
    """Configuración para producción."""

    DEBUG = False

    # En producción se exige una clave secreta propia.
    SECRET_KEY = os.getenv("SECRET_KEY")

    # Usar PostgreSQL si existe DATABASE_URL;
    # de lo contrario, utilizar SQLite en instance.
    DATABASE_URL = os.getenv("DATABASE_URL")

    if DATABASE_URL:
        SQLALCHEMY_DATABASE_URI = DATABASE_URL.replace(
            "postgres://",
            "postgresql://",
            1
        )
    else:
        SQLALCHEMY_DATABASE_URI = (
            "sqlite:///" + DATABASE_PATH.as_posix()
        )


from pathlib import Path

from sqlalchemy import (
    MetaData,
    Table,
    URL,
    create_engine,
    select,
    text,
)

from run import app
from app.extensions import db


# Base SQLite original: solamente lectura.
SQLITE_PATH = Path("instance/vetcare.db").resolve()

# Orden que respeta las claves foráneas.
TABLAS = [
    "usuarios",
    "clientes",
    "veterinarios",
    "mascotas",
    "citas",
    "historiales",
    "vacunas",
    "pagos",
]


def migrar():
    if not SQLITE_PATH.exists():
        raise FileNotFoundError(
            f"No se encontró la base SQLite: {SQLITE_PATH}"
        )

    origen = create_engine(
        URL.create("sqlite", database=str(SQLITE_PATH))
    )

    with app.app_context():
        destino = db.engine

        metadata_origen = MetaData()
        metadata_destino = MetaData()

        metadata_origen.reflect(bind=origen)
        metadata_destino.reflect(bind=destino)

        print("\n=== INICIANDO TRANSFERENCIA ===")

        # Comprobar que existen todas las tablas.
        for nombre in TABLAS:
            if nombre not in metadata_origen.tables:
                raise RuntimeError(
                    f"No existe la tabla {nombre} en SQLite."
                )

            if nombre not in metadata_destino.tables:
                raise RuntimeError(
                    f"No existe la tabla {nombre} en PostgreSQL."
                )

        resultados = {}

        # La transacción garantiza que, ante un error,
        # no quede una transferencia incompleta.
        with origen.connect() as conexion_origen:
            with destino.begin() as conexion_destino:

                for nombre in TABLAS:
                    tabla_origen = Table(
                        nombre,
                        metadata_origen,
                        autoload_with=origen,
                    )

                    tabla_destino = Table(
                        nombre,
                        metadata_destino,
                        autoload_with=destino,
                    )

                    columnas_origen = [
                        columna.name
                        for columna in tabla_origen.columns
                    ]

                    columnas_destino = [
                        columna.name
                        for columna in tabla_destino.columns
                    ]

                    if columnas_origen != columnas_destino:
                        raise RuntimeError(
                            f"Las columnas de {nombre} no coinciden."
                        )

                    # No sobrescribir registros existentes.
                    cantidad_destino = conexion_destino.execute(
                        select(tabla_destino).limit(1)
                    ).first()

                    if cantidad_destino is not None:
                        raise RuntimeError(
                            f"La tabla {nombre} no está vacía. "
                            "Se canceló la transferencia."
                        )

                    registros = [
                        dict(fila)
                        for fila in conexion_origen.execute(
                            select(tabla_origen)
                        ).mappings()
                    ]

                    if registros:
                        conexion_destino.execute(
                            tabla_destino.insert(),
                            registros,
                        )

                    resultados[nombre] = len(registros)

                    print(
                        f"{nombre}: {len(registros)} registros copiados"
                    )

                # Ajustar secuencias de identificadores.
                for nombre in TABLAS:
                    consulta = text(
                        f"""
                        SELECT setval(
                            pg_get_serial_sequence(
                                :nombre_tabla, 'id'
                            ),
                            COALESCE(MAX(id), 1),
                            MAX(id) IS NOT NULL
                        )
                        FROM public."{nombre}"
                        """
                    )

                    conexion_destino.execute(
                        consulta,
                        {"nombre_tabla": f"public.{nombre}"},
                    )

        print("\n=== TRANSFERENCIA COMPLETADA ===")
        print("Total de registros:", sum(resultados.values()))

        for nombre, cantidad in resultados.items():
            print(f"{nombre}: {cantidad}")

    origen.dispose()


if __name__ == "__main__":
    try:
        migrar()
    except Exception as error:
        print("\nERROR: La transferencia no se completó.")
        print(type(error).__name__, error)
        raise

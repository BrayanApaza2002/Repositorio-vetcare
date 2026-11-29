
from pathlib import Path
from urllib.parse import quote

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

    # Abrir SQLite en modo de solo lectura.
    sqlite_url = (
        f"sqlite:///file:{quote(str(SQLITE_PATH).replace(chr(92), '/'))}"
        "?mode=ro&uri=true"
    )

    origen = create_engine(sqlite_url)

    try:
        with origen.connect() as conexion_origen:
            with app.app_context():
                destino = db.engine

                conexion_destino = destino.connect()
                try:
                    base_actual = conexion_destino.execute(
                        text("SELECT current_database()")
                    ).scalar_one()

                    if base_actual != "vetcare":
                        raise RuntimeError(
                            "Base de datos incorrecta. "
                            f"Se esperaba vetcare y se encontró {base_actual}."
                        )
                finally:
                    conexion_destino.close()

                metadata_origen = MetaData()
                metadata_destino = MetaData()

                metadata_origen.reflect(bind=origen)
                metadata_destino.reflect(bind=destino)

                print("\n=== INICIANDO TRANSFERENCIA ===")

                # Comprobar que existan todas las tablas.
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

                # Toda la transferencia utiliza una transacción.
                with destino.begin() as conexion_destino:

                    # Comprobar primero que todas las tablas estén vacías.
                    for nombre in TABLAS:
                        tabla = metadata_destino.tables[nombre]

                        existe = conexion_destino.execute(
                            select(tabla).limit(1)
                        ).first()

                        if existe is not None:
                            raise RuntimeError(
                                f"La tabla {nombre} no está vacía. "
                                "Se canceló la transferencia."
                            )

                    # Copiar los registros.
                    for nombre in TABLAS:
                        tabla_origen = metadata_origen.tables[nombre]
                        tabla_destino = metadata_destino.tables[nombre]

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

                    # Ajustar secuencias seriales de PostgreSQL.
                    for nombre in TABLAS:
                        tabla = metadata_destino.tables[nombre]

                        if "id" not in tabla.columns:
                            continue

                        consulta = text(
                            """
                            SELECT setval(
                                pg_get_serial_sequence(
                                    :nombre_tabla, 'id'
                                ),
                                COALESCE(MAX(id), 1),
                                MAX(id) IS NOT NULL
                            )
                            FROM public."%s"
                            """ % nombre
                        )

                        conexion_destino.execute(
                            consulta,
                            {"nombre_tabla": f"public.{nombre}"},
                        )

                print("\n=== TRANSFERENCIA COMPLETADA ===")
                print(
                    "Total de registros:",
                    sum(resultados.values())
                )

                for nombre, cantidad in resultados.items():
                    print(f"{nombre}: {cantidad}")

    finally:
        origen.dispose()


if __name__ == "__main__":
    try:
        migrar()
    except Exception as error:
        print("\nERROR: La transferencia no se completó.")
        print(type(error).__name__, error)
        raise

import csv
import json
from pathlib import Path
from typing import Any


def procesar_lecturas(ruta_csv: Path, ruta_salida: Path) -> dict[str, Any]:
    alertas: list[dict[str, Any]] = []
    filas_corruptas: list[dict[str, str]] = []
    total_filas = 0

    # utf-8-sig tolera BOM si el CSV se guardó desde Excel o PowerShell
    with ruta_csv.open(mode="r", encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)

        for fila in lector:
            total_filas += 1
            try:
                valor = float(fila["temperatura_c"])
                rango_min = float(fila["rango_min"])
                rango_max = float(fila["rango_max"])
            except (ValueError, TypeError, KeyError):
                filas_corruptas.append(dict(fila))
                continue

            if valor < rango_min or valor > rango_max:
                estado = "BAJO" if valor < rango_min else "ALTO"
                alertas.append(
                    {
                        "timestamp": fila["timestamp"],
                        "sensor_id": fila["sensor_id"],
                        "temperatura_c": valor,
                        "rango_min": rango_min,
                        "rango_max": rango_max,
                        "estado": estado,
                    }
                )

    resumen = {
        "total_filas_procesadas": total_filas,
        "total_alertas": len(alertas),
        "total_filas_corruptas": len(filas_corruptas),
        "alertas": alertas,
        "filas_corruptas": filas_corruptas,
    }

    ruta_salida.write_text(
        json.dumps(resumen, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return resumen


if __name__ == "__main__":
    base = Path(__file__).parent
    resultado = procesar_lecturas(
        ruta_csv=base / "sensores.csv",
        ruta_salida=base / "reporte_alertas.json",
    )
    print(
        f"Listo: {resultado['total_alertas']} alertas y "
        f"{resultado['total_filas_corruptas']} filas corruptas."
    )
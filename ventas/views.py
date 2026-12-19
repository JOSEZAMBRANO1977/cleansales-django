
import pandas as pd
from django.shortcuts import render

import pandas as pd
from django.shortcuts import render

from ventas.services.procesador import (
    procesar_archivo_ventas,
    procesar_dataframe_ventas,
)


def index(request):
    error = None
    origen = "Muestra interna"

    if request.method == "POST" and request.FILES.get("archivo"):
        archivo = request.FILES["archivo"]
        try:
            resumen = procesar_archivo_ventas(archivo)
            origen = archivo.name
        except Exception as exc:
            error = str(exc)
            resumen = {
                "filas_originales": 0,
                "filas_limpias": 0,
                "filas_descartadas": 0,
                "total_ventas": 0.0,
                "registros": [],
            }
    else:
        muestra = pd.DataFrame([
            {"producto": " Teclado ", "cantidad": 2, "precio": 25.0},
            {"producto": "Teclado", "cantidad": 2, "precio": 25.0},
            {"producto": "Mouse", "cantidad": 3, "precio": 15.0},
            {"producto": "Error", "cantidad": None, "precio": 10.0},
        ])
        resumen = procesar_dataframe_ventas(muestra)

    return render(
        request,
        "ventas/index.html",
        {"resumen": resumen, "origen": origen, "error": error},
    )

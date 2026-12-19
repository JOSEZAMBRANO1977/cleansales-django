
import pandas as pd
from django.shortcuts import render
from ventas.services.procesador import procesar_dataframe_ventas


def index(request):
    muestra = pd.DataFrame([
        {"producto": " Teclado ", "cantidad": 2, "precio": 25.0},
        {"producto": "Teclado", "cantidad": 2, "precio": 25.0},
        {"producto": "Mouse", "cantidad": 3, "precio": 15.0},
        {"producto": "Error", "cantidad": None, "precio": 10.0},
    ])
    resumen = procesar_dataframe_ventas(muestra)
    return render(request, "ventas/index.html", {"resumen": resumen})


import pandas as pd
from django.test import TestCase
from django.urls import reverse

from ventas.services.procesador import (
    procesar_archivo_ventas,
    procesar_dataframe_ventas,
)


class VentasCoreTests(TestCase):
    def test_index_responde_200_y_muestra_resumen(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "CleanSales")
        self.assertContains(response, "95.0")

    def test_procesador_limpia_duplicados_y_nulos(self):
        df = pd.DataFrame([
            {"producto": " Teclado ", "cantidad": 2, "precio": 25.0},
            {"producto": "Teclado", "cantidad": 2, "precio": 25.0},
            {"producto": "Mouse", "cantidad": 3, "precio": 15.0},
            {"producto": "Error", "cantidad": None, "precio": 10.0},
        ])
        resultado = procesar_dataframe_ventas(df)
        self.assertEqual(resultado["filas_originales"], 4)
        self.assertEqual(resultado["filas_limpias"], 2)
        self.assertEqual(resultado["total_ventas"], 95.0)

    def test_procesador_rechaza_formato_no_soportado(self):
        with self.assertRaises(ValueError):
            procesar_archivo_ventas("ventas_enero.txt")

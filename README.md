
# CleanSales

Aplicación web en **Django**, **pandas** y **openpyxl** para limpiar, validar y resumir reportes de ventas en formatos **CSV** y **XLSX**.

## Qué hace
- Recibe archivos `.csv`, `.xlsx` o `.xls` desde la vista principal (o usa una muestra interna por defecto).
- Normaliza nombres de columnas (minúsculas y sin espacios extra).
- Limpia espacios en `producto`, convierte `cantidad` y `precio` a numérico, descarta filas inválidas/nulas/negativas y elimina duplicados.
- Calcula `subtotal` y `total_ventas`, mostrando un resumen en HTML.

## Columnas esperadas
| Columna | Tipo | Regla |
| :--- | :--- | :--- |
| `producto` | texto | Obligatoria, sin espacios extremos |
| `cantidad` | numérico | Obligatoria, mayor que `0` |
| `precio` | numérico | Obligatoria, mayor o igual que `0` |

Ejemplo rápido de CSV:
- `producto,cantidad,precio`
- `Teclado,2,25.0`
- `Mouse,3,15.0`

## Cómo ejecutar en local (Windows)
1. Abre la carpeta `C:\Proyectos\cleansales` y activa `venv\Scripts\activate`.
2. Ejecuta `python manage.py check` y `python manage.py runserver`.
3. Abre `http://127.0.0.1:8000/`.

## Pruebas unitarias
Ejecuta `python manage.py test -v 2`.

## Estructura principal
- `config/`: configuración y enrutamiento raíz de Django.
- `ventas/services/procesador.py`: lógica de limpieza y lectura con `pandas`/`openpyxl`.
- `ventas/views.py`: manejo de `GET` (muestra) y `POST` (`request.FILES`).
- `ventas/templates/ventas/index.html`: formulario de carga y resumen.
- `ventas/tests.py`: pruebas de vista, limpieza y validación de formatos.


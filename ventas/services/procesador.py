
import pandas as pd


def procesar_dataframe_ventas(df: pd.DataFrame) -> dict:
    if df.empty:
        return {
            "filas_originales": 0,
            "filas_limpias": 0,
            "total_ventas": 0.0,
            "registros": [],
        }

    filas_originales = len(df)
    limpio = df.copy()
    limpio.columns = [str(col).strip().lower() for col in limpio.columns]

    if {"producto", "cantidad", "precio"}.issubset(limpio.columns):
        limpio["producto"] = limpio["producto"].astype(str).str.strip()
        limpio["cantidad"] = pd.to_numeric(limpio["cantidad"], errors="coerce")
        limpio["precio"] = pd.to_numeric(limpio["precio"], errors="coerce")
        limpio = limpio.dropna(subset=["producto", "cantidad", "precio"])
        limpio = limpio[(limpio["cantidad"] > 0) & (limpio["precio"] >= 0)]
        limpio = limpio.drop_duplicates()
        limpio["subtotal"] = limpio["cantidad"] * limpio["precio"]
        total_ventas = float(limpio["subtotal"].sum())
    else:
        requeridas = {"producto", "cantidad", "precio"}
        faltantes = sorted(requeridas - set(limpio.columns))
        if faltantes:
                  raise ValueError(
                      f"Faltan columnas requeridas: {', '.join(faltantes)}. "
                      "Usa producto, cantidad y precio."
        )

        

    return {"filas_descartadas": max(filas_originales - len(limpio), 0),
        "filas_originales": filas_originales,
        "filas_limpias": len(limpio),
        "total_ventas": round(total_ventas, 2),
        "registros": limpio.to_dict(orient="records"),
    }


def procesar_archivo_ventas(archivo) -> dict:
    nombre = str(getattr(archivo, "name", archivo)).lower()
    if nombre.endswith(".csv"):
        df = pd.read_csv(archivo)
    elif nombre.endswith((".xlsx", ".xls")):
        df = pd.read_excel(archivo, engine="openpyxl")
    else:
        raise ValueError("Formato no soportado. Usa CSV o XLSX.")
    return procesar_dataframe_ventas(df)

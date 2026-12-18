from django.db import models

class LoteImportacion(models.Model):
    archivo_original = models.FileField(upload_to="uploads/")
    fecha_carga = models.DateTimeField(auto_now_add=True)
    filas_procesadas = models.IntegerField(default=0)
    filas_descartadas = models.IntegerField(default=0)

    def __str__(self):
        return f"Lote #{self.id} - {self.fecha_carga.strftime('%Y-%m-%d %H:%M')}"


class VentaLimpia(models.Model):
    lote = models.ForeignKey(
        LoteImportacion, on_delete=models.CASCADE, related_name="ventas"
    )
    fecha = models.DateField()
    producto = models.CharField(max_length=150)
    categoria = models.CharField(max_length=100)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    vendedor = models.CharField(max_length=100)


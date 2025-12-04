from material import Material

class AudioLibro(Material):
    def __init__(self, codigo, titulo, precio_base, duracion, narrador):
        super().__init__(codigo, titulo, precio_base)
        self.duracion = duracion
        self.narrador = narrador

    def obtener_tipo(self):
        return "Audiolibro"

    def mostrar_informacion(self):
        return f"[Audio Libro] {self.titulo} - Duración: {self.duracion} min, Narrador: {self.narrador}"

    def calcular_costo_descarga(self):
        costo = self.precio_base
        if self.duracion > 120:
            costo *= 1.20
        return costo

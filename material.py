from recurso_digital import RecursoDigital

class Material(RecursoDigital):

    def __init__(self, codigo, titulo, precio_base):
        self._validar_codigo(codigo)
        self._validar_precio(precio_base)

        self.codigo = codigo
        self.titulo = titulo
        self.precio_base = precio_base

    # -------- MÉTODOS ESTÁTICOS --------
    @staticmethod
    def _validar_codigo(codigo):
        if not codigo or codigo.strip() == "":
            raise ValueError("El código no puede estar vacío.")

    @staticmethod
    def _validar_precio(precio):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")

    # -------- MÉTODO MÁGICO --------
    def __str__(self):
        return f"{self.codigo} – {self.titulo} (${self.precio_base})"

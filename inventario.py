class InventarioBiblioteca:

    def __init__(self):
        self.recursos = []

    def agregar(self, recurso):
        self.recursos.append(recurso)

    def listar(self):
        for r in self.recursos:
            print(r.mostrar_informacion())

    # Metodos magicos para facilitar la iteración
    def __len__(self):
        return len(self.recursos)

    def __getitem__(self, index):
        return self.recursos[index]

    # Reporte final (polimorfismo)
    def generar_reporte(self):
        print("\n<--- Reporte Final --->")
        total = 0
        for r in self.recursos:
            costo = r.calcular_costo_descarga()  
            total += costo
            print(f"\n{r.obtener_tipo()} | {r.titulo}\nCosto descarga: ${costo:.2f}")

        print(f"\nTotal General: ${total:.2f}")

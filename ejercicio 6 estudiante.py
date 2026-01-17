class ListaEnlazada:
    def __init__(self):
        self.cabeza = None

    # a) Agregar estudiante
    def agregar_estudiante(self, cedula, nombre, apellido, correo, nota):
        nuevo = Estudiante(cedula, nombre, apellido, correo, nota)

        if nota >= 7:  # Aprobado → inicio
            nuevo.siguiente = self.cabeza
            self.cabeza = nuevo
        else:  # Reprobado → final
            if self.cabeza is None:
                self.cabeza = nuevo
            else:
                actual = self.cabeza
                while actual.siguiente:
                    actual = actual.siguiente
                actual.siguiente = nuevo

    # b) Buscar estudiante por cédula
    def buscar_por_cedula(self, cedula):
        actual = self.cabeza
        while actual:
            if actual.cedula == cedula:
                return actual
            actual = actual.siguiente
        return None

    # c) Eliminar estudiante
    def eliminar_estudiante(self, cedula):
        if self.cabeza is None:
            return

        if self.cabeza.cedula == cedula:
            self.cabeza = self.cabeza.siguiente
            return

        actual = self.cabeza
        while actual.siguiente and actual.siguiente.cedula != cedula:
            actual = actual.siguiente

        if actual.siguiente:
            actual.siguiente = actual.siguiente.siguiente

    # d) Total aprobados
    def total_aprobados(self):
        contador = 0
        actual = self.cabeza
        while actual:
            if actual.nota >= 7:
                contador += 1
            actual = actual.siguiente
        return contador

    # e) Total reprobados
    def total_reprobados(self):
        contador = 0
        actual = self.cabeza
        while actual:
            if actual.nota < 7:
                contador += 1
            actual = actual.siguiente
        return contador

    def mostrar(self):
        actual = self.cabeza
        while actual:
            print(f"{actual.cedula} - {actual.nombre} {actual.apellido} - Nota: {actual.nota}")
            actual = actual.siguiente


class ListaEnlazadaVehiculos:
    def __init__(self):
        self.cabeza = None

    # a) Agregar vehículo
    def agregar_vehiculo(self, placa, marca, modelo, anio, precio):
        nuevo = Vehiculo(placa, marca, modelo, anio, precio)

        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo

    # b) Buscar vehículo por placa
    def buscar_por_placa(self, placa):
        actual = self.cabeza
        while actual:
            if actual.placa == placa:
                return actual
            actual = actual.siguiente
        return None

    # c) Ver vehículos por año
    def ver_por_anio(self, anio):
        actual = self.cabeza
        encontrado = False
        while actual:
            if actual.anio == anio:
                print(f"{actual.placa} - {actual.marca} {actual.modelo} - ${actual.precio}")
                encontrado = True
            actual = actual.siguiente

        if not encontrado:
            print("No existen vehículos registrados para ese año.")

    # d) Ver todos los vehículos registrados
    def mostrar_todos(self):
        if self.cabeza is None:
            print("No hay vehículos registrados.")
            return

        actual = self.cabeza
        while actual:
            print(f"{actual.placa} | {actual.marca} | {actual.modelo} | {actual.anio} | ${actual.precio}")
            actual = actual.siguiente

    # e) Eliminar carro registrado
    def eliminar_vehiculo(self, placa):
        if self.cabeza is None:
            return

        if self.cabeza.placa == placa:
            self.cabeza = self.cabeza.siguiente
            return

        actual = self.cabeza
        while actual.siguiente and actual.siguiente.placa != placa:
            actual = actual.siguiente

        if actual.siguiente:
            actual.siguiente = actual.siguiente.siguiente

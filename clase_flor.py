class Flor:
    def __init__(self, color, tamaño, aspecto):
        self.color = color
        self.tamaño = tamaño
        self.aspecto = aspecto

    def imprimir(self):
        print(f"Color: {self.color}")
        print(f"Tamaño: {self.tamaño}")
        print(f"Aspecto: {self.aspecto}")


if __name__ == "__main__":
    flor1 = Flor("Rojo", "Grande", "Hermosa")
    flor1.imprimir()

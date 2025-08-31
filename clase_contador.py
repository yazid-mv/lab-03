class Contador:
    def __init__(self, valor=0):
        self.valor = valor

    def obtener(self):
        print(f"Valor actual: {self.valor}")

    def reiniciar(self):
        self.valor = 0

    def incrementar(self):
        self.valor += 1


if __name__ == "__main__":
    c = Contador()
    c.obtener()
    c.incrementar()
    c.incrementar()
    c.obtener()
    c.reiniciar()
    c.obtener()

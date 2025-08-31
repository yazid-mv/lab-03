class DNA:
    def __init__(self, secuencia):
        self.secuencia = secuencia.upper()

    def contar_bases(self):
        return {
            "A": self.secuencia.count("A"),
            "C": self.secuencia.count("C"),
            "G": self.secuencia.count("G"),
            "T": self.secuencia.count("T")
        }

    def fusionar(self, otra_secuencia):
        return DNA(self.secuencia + otra_secuencia.secuencia)

    def composicion(self):
        total = len(self.secuencia)
        conteos = self.contar_bases()
        return {base: round((conteos[base] / total) * 100, 2) for base in conteos}

    def similitud(self, otra_secuencia):
        coincidencias = sum(1 for a, b in zip(self.secuencia, otra_secuencia.secuencia) if a == b)
        longitud = min(len(self.secuencia), len(otra_secuencia.secuencia))
        return round((coincidencias / longitud) * 100, 2) if longitud > 0 else 0.0


if __name__ == "__main__":
    adn1 = DNA("ATCGATCGA")
    adn2 = DNA("ATGGATCAA")

    print("Conteo bases:", adn1.contar_bases())
    print("Composición:", adn1.composicion())
    print("Similitud con adn2:", adn1.similitud(adn2), "%")

    fusion = adn1.fusionar(adn2)
    print("Secuencia fusionada:", fusion.secuencia)

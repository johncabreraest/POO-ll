class Libro:
    def __init__(self, codigo, titulo, autor, ejemplares):
        self.codigo = codigo
        self.titulo = titulo
        self.autor = autor
        self.ejemplares = ejemplares

    def prestar(self, cantidad):
        if cantidad <= 0:
            raise ValueError("la cantidad debe ser mayor que cero.")
        if cantidad > self.ejemplares:
            raise ValueError(f"solo hay {self.ejemplares} ejemplares.")
        self.ejemplares -= cantidad


class GestorLibro:
    def __init__(self):
        self.libros = [
            Libro(1, "Python para todos", "Charles Severance", 5),
            Libro(2, "Aprende Java", "Ana Torres", 3),
        ]

    def registrar(self, titulo, autor, ejemplares):
        if titulo.strip() == "":
            raise ValueError("escriba el campo «Título».")
        if autor.strip() == "":
            raise ValueError("escriba el campo «Autor».")
        if ejemplares <= 0:
            raise ValueError("los ejemplares deben ser mayor que cero.")

        nuevo = Libro(
            len(self.libros) + 1,
            titulo.strip(),
            autor.strip(),
            ejemplares,
        )
        self.libros.append(nuevo)
        return nuevo

    def buscar(self, codigo):
        for libro in self.libros:
            if libro.codigo == codigo:
                return libro
        raise ValueError("no existe ese código.")

    def prestar(self, codigo, cantidad):
        libro = self.buscar(codigo)
        libro.prestar(cantidad)
        return libro

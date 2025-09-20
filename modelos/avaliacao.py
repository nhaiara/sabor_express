class Avaliacao:
    def __init__(self, cliente, nota, comentario):
        self._cliente = cliente
        self._nota = nota
        self._comentario = comentario

    def __str__(self):
        return f"Avaliação(cliente='{self._cliente}', nota={self._nota}, comentário='{self._comentario}')"
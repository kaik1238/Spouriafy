class Cancion:
    """Representa una canción del catálogo o de la lista de reproducción."""

    def __init__(self, id: str, titulo: str, artista: str, duracion: int):
        if not isinstance(id, str) or id.strip() == "":
            raise ValueError("El id no puede estar vacío")
        if not isinstance(titulo, str) or titulo.strip() == "":
            raise ValueError("El título no puede estar vacío")
        if not isinstance(artista, str) or artista.strip() == "":
            raise ValueError("El artista no puede estar vacío")
        # En Python bool hereda de int, por lo que debemos descartarlo explícitamente
        if isinstance(duracion, bool) or not isinstance(duracion, int) or duracion < 0:
            raise ValueError("La duración debe ser un entero mayor o igual que 0")

        self.id = id.strip()
        self.titulo = titulo.strip()
        self.artista = artista.strip()
        self.duracion = duracion

    def __str__(self) -> str:
        """Devuelve la representación 'id titulo - artista (m:ss)' o '(h:mm:ss)'."""
        if self.duracion < 3600:
            minutos = self.duracion // 60
            segundos = self.duracion % 60
            duracion_formateada = f"{minutos}:{segundos:02d}"
        else:
            horas = self.duracion // 3600
            resto = self.duracion % 3600
            minutos = resto // 60
            segundos = resto % 60
            duracion_formateada = f"{horas}:{minutos:02d}:{segundos:02d}"

        return f"{self.id} {self.titulo} - {self.artista} ({duracion_formateada})"

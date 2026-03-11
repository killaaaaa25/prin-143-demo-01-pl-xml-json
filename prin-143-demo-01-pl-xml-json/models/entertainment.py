import py_serializable

@py_serializable.serializable_class
class Entertainment:
    def __init__(self, *, movieName: str, genre: str, rating: float, releaseDate: str, director: str) -> None:
        self._movieName = movieName
        self._genre = genre
        self._rating = rating
        self._releaseDate = releaseDate
        self._director = director

    @property
    def movieName(self) -> str:
        return self._movieName

    @property
    def genre(self) -> str:
        return self._genre

    @property
    def rating(self) -> float:
        return self._rating

    @property
    def releaseDate(self) -> str:
        return self._releaseDate

    @property
    def director(self) -> str:
        return self._director
import py_serializable

@py_serializable.serializable_class
class Government:
    def __init__(self, *, name: str, position: str, partylist: str, birthday: str, yearsOfService: int) -> None:
        self._name = name
        self._position = position
        self._partylist = partylist
        self._birthday = birthday
        self._yearsOfService = yearsOfService

    @property
    def name(self) -> str:
        return self._name

    @property
    def position(self) -> str:
        return self._position

    @property
    def partylist(self) -> str:
        return self._partylist

    @property
    def birthday(self) -> str:
        return self._birthday

    @property
    def yearsOfService(self) -> int:
        return self._yearsOfService
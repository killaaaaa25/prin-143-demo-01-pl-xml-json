import py_serializable

@py_serializable.serializable_class
class Banking:
    def __init__(self, *, accountName: str, accountNumber: int, accountBalance: int, bankName: str, transactionRecords: int) -> None:
        self._accountName = accountName
        self._accountNumber = accountNumber
        self._accountBalance = accountBalance
        self._bankName = bankName
        self._transactionRecords = transactionRecords

    @property
    def accountName(self) -> str:
        return self._accountName

    @property
    def accountNumber(self) -> int:
        return self._accountNumber

    @property
    def accountBalance(self) -> int:
        return self._accountBalance

    @property
    def bankName(self) -> str:
        return self._bankName

    @property
    def transactionRecords(self) -> int:
        return self._transactionRecords
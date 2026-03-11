import py_serializable

@py_serializable.serializable_class
class RecordManagement:
    def __init__(self, *, studentName: str, studentId: str, birthday: str, course: str, department: str) -> None:
        self._studentName = studentName
        self._studentId = studentId
        self._birthday = birthday
        self._course = course
        self._department = department

    @property
    def studentName(self) -> str:
        return self._studentName

    @property
    def studentId(self) -> str:
        return self._studentId

    @property
    def birthday(self) -> str:
        return self._birthday

    @property
    def course(self) -> str:
        return self._course

    @property
    def department(self) -> str:
        return self._department
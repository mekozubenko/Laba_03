from dataclasses import dataclass
from .errors import InvalidDataError

@dataclass
class MediaItem:
    """Категория = жанр."""
    item_id: str
    title: str
    category: str
    year: int
    creator: str
    duration_sec: int

    def __post_init__(self):
        if not isinstance(self.item_id, str) or not self.item_id.strip():
            raise InvalidDataError("ID медиафайла должен быть непустой строкой.")
        if not isinstance(self.title, str) or not self.title.strip():
            raise InvalidDataError("Название не может быть пустым.")
        if not isinstance(self.category, str) or not self.category.strip():
            raise InvalidDataError("Категория не может быть пустой.")
        if not isinstance(self.creator, str) or not self.creator.strip():
            raise InvalidDataError("Поле _Автор или режиссер_ не может быть пустым.")

        if type(self.year) is not int or not (self.year <= 2026):
            raise InvalidDataError("Год выпуска должен быть целым числом до 2026")
        if type(self.duration_sec) is not int or not (self.duration_sec > 0):
            raise InvalidDataError("Длительность должна быть больше 0 секунд.")

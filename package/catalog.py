from package.models import MediaItem
from package.errors import DuplicateError, ItemNotFoundError, InvalidDataError

class MediaCatalog:
    """
    Каталог медиатеки.
    Элементы возвращаются в порядке добавления.
    """

    def __init__(self):
        self._items: dict[str, MediaItem] = {}

    def add(self, item: MediaItem) -> None:
        if not isinstance(item, MediaItem):
            raise InvalidDataError("В каталог можно добавлять объекты только вида MediaItem.")
        if item.item_id in self._items:
            raise DuplicateError(f'Объект с ID {item.item_id} уже был добавлен в каталог.')
        self._items[item.item_id] = item

    def get(self, item_id: str) -> MediaItem:
        if item_id not in self._items:
            raise ItemNotFoundError(f'едиаобъект с ID {item_id} не найден :с')
        return self._items[item_id]

    def remove(self, item_id: str) -> None:
        if item_id not in self._items:
            raise ItemNotFoundError(f"Невозможно удалить объект с ID {item_id}, он не найден в медиатеке :с")
        del self._items[item_id]

    def find_by_category(self, category: str) -> list[MediaItem]:
        result = []
        for item in self._items.values():
            if item.category == category:
                result.append(item)
        return result

    def find_by_name(self, query: str) -> list[MediaItem]:
        search_query = query.lower()
        result = []
        for item in self._items.values():
            if search_query in item.title.lower():
                result.append(item)
        return result

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self):
        return iter(self._items.values())

    def __contains__(self, item_id: str) -> bool:
        return item_id in self._items
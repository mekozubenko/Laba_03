class CatalogError(Exception):
    """Базовое исключение всех ошибок каталога."""
    pass

class InvalidDataError(CatalogError):
    """Ошибка при создании объекта с неверными данными."""
    pass

class DuplicateError(CatalogError):
    """Ошибка при попытке добавить объект с уэе существующим ID."""
    pass

class ItemNotFoundError(CatalogError):
    """Ошибка, если в файле указана неизвестная версия формата."""
    pass

class UnsupportedFormatVersionError(CatalogError):
    """Ошибка неподдерживаемой версии формата."""
    pass

class BrokenFileError(CatalogError):
    """Ошибка, если файл поврежден или имеет неверную структуру."""
    pass

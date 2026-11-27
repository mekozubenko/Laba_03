from package.catalog import MediaCatalog
from package.storage import load_from_json
from package.errors import BrokenFileError

catalog = MediaCatalog()

# 1. Загружаем хороший файл
load_from_json(catalog, "valid_media.json")
print("Загружено элементов из valid_media.json:", len(catalog))  # Ожидаем: 3

# 2. Пытаемся загрузить битый файл
try:
    load_from_json(catalog, "broken_media.json")
except BrokenFileError as e:
    print("Поймана ожидаемая ошибка:", e)

# Проверяем, что старые 3 элемента остались, а mov_ok из битого файла не добавился
print("Элементов в каталоге после ошибки:", len(catalog))  # Ожидаем: 3
print("Есть ли mov_ok в каталоге?", "mov_ok" in catalog)   # Ожидаем: False

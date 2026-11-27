import json
from dataclasses import asdict

from package.models import MediaItem
from package.catalog import MediaCatalog
from package.errors import BrokenFileError, InvalidDataError, ItemNotFoundError, DuplicateError, UnsupportedFormatVersionError

CURRENT_FORMAT_VERSION = 1

def save_to_json(catalog: MediaCatalog, filepath: str) -> None:

    data = {
        "format_version": CURRENT_FORMAT_VERSION,
        "items": [asdict(item) for item in catalog],
    }
    with open(filepath, 'w', encoding = "utf-8") as file:
        json.dump(data, file, ensure_ascii = False, indent = 2)

def load_from_json(catalog: MediaCatalog, filepath: str) -> None:
    try:
        with open(filepath, 'r', encoding = "utf-8") as file:
            data = json.load(file)
    except (OSError, json.JSONDecodeError) as err:
        raise BrokenFileError("Файл поврежден, недоступен или не является корректным JSON.") from err

    if not isinstance(data, dict):
        raise BrokenFileError("Объект JSON должен юыть словарем.")

    if "format_version" not in data or "items" not in data:
        raise BrokenFileError("В файле отсутствуют обязательные поля format_version или items.")

    version = data["format_version"]
    if type(version) is not int or version != CURRENT_FORMAT_VERSION:
        raise UnsupportedFormatVersionError(f"Неподдерживаемая версия формата: {version}")

    if not isinstance(data["items"], list):
        raise BrokenFileError("Поле 'items' должно быть списком.")

    temp_catalog = MediaCatalog()

    for raw_item in data["items"]:
        if not isinstance(raw_item, dict):
            raise BrokenFileError("Каждый элемент в 'items' должен быть словарем.")

        try:
            item = MediaItem(
                item_id = raw_item["item_id"],
                title = raw_item["title"],
                category = raw_item["category"],
                year = raw_item["year"],
                creator = raw_item["creator"],
                duration_sec=raw_item["duration_sec"],
            )
            temp_catalog.add(item)
        except KeyError as err:
            raise BrokenFileError(f"В записи не хватает обязательного поля: {err}") from err
        except (InvalidDataError, DuplicateError) as err:
            raise BrokenFileError(f"Некорректные данные внутри файла: {err}") from err

    catalog._items.clear()
    for item in temp_catalog:
        catalog.add(item)

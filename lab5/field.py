from collections.abc import Iterable, Iterator, Mapping


def field(items: Iterable[Mapping[str, object]], *keys: str) -> Iterator[object]:
    """Выбрать указанные поля, пропуская отсутствующие значения и None."""
    if not keys:
        raise ValueError("Укажите хотя бы одно поле")

    if len(keys) == 1:
        return (
            value for item in items if (value := item.get(keys[0])) is not None
        )

    return _select_fields(items, keys)


def _select_fields(
    items: Iterable[Mapping[str, object]], keys: tuple[str, ...]
) -> Iterator[dict[str, object]]:
    for item in items:
        selected = {
            key: value for key in keys if (value := item.get(key)) is not None
        }
        if selected:
            yield selected

import pytest

from field import field


def test_extracts_one_field_and_skips_missing_values():
    goods = [{"title": "Ковёр"}, {}, {"title": None}, {"title": "Диван"}]

    assert list(field(goods, "title")) == ["Ковёр", "Диван"]


def test_extracts_multiple_fields_and_skips_empty_results():
    goods = [{"title": "Ковёр", "price": 2000, "color": "green"},
             {"title": "Диван", "price": None}, {"color": "black"}]

    assert list(field(goods, "title", "price")) == [
        {"title": "Ковёр", "price": 2000},
        {"title": "Диван"},
    ]


def test_zero_is_a_valid_value():
    goods = [{"price": 0}, {"price": None}, {}]

    assert list(field(goods, "price")) == [0]


def test_requires_at_least_one_field():
    with pytest.raises(ValueError, match="Укажите хотя бы одно поле"):
        field([])

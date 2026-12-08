import json

from pytest_bdd import given, parsers, scenarios, then, when

from field import field


scenarios("features/field.feature")


@given("список товаров с неполными данными", target_fixture="goods")
def goods():
    return [
        {"title": "Ковёр", "price": 2000},
        {"title": "Диван", "price": None},
        {"title": None, "price": 0},
        {"color": "black"},
    ]


@when(parsers.parse("выбираются поля {keys}"), target_fixture="result")
def select_fields(goods, keys):
    return list(field(goods, *keys.split(", ")))


@then(parsers.parse("результат равен {expected}"))
def check_result(result, expected):
    assert result == json.loads(expected)

import pytest


@pytest.fixture(scope="module")
def module_data():
    print("\n[MODULE] Подготовка данных один раз на файл")
    return {"user": "Kirill"}


def test_first(session_resource, module_data):
    assert session_resource == "общий ресурс"
    assert module_data["user"] == "Kirill"


def test_second(session_resource, module_data):
    assert module_data["user"] == "Kirill"

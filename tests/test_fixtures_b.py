import pytest


@pytest.fixture(autouse=True)
def auto_log():
    print("\n[AUTOUSE] Авто-подготовка без передачи в скобки теста")


def test_from_second_file(session_resource):
    assert session_resource == "общий ресурс"

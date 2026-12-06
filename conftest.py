import pytest
from _pytest.main import Session


@pytest.fixture(scope="session")
def session_resource():
    print("\n[session] Начало прогона: открыли общий ресурс")
    yield "общий ресурс"
    print("\n[session] Конец прогона: закрыли и убрали за собой")
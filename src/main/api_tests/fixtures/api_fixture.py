import pytest

from src.main.api_tests.classes.api_manager import ApiManager


@pytest.fixture
def api_manager(created_obj):
    return ApiManager(created_obj)





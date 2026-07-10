import pytest
import logging
from typing import List, Any

from src.main.api_tests.classes.api_manager import ApiManager
from src.main.api_tests.models.create_user_response import CreateUserResponse


@pytest.fixture
def created_obj():
    objects: List[Any] = []
    yield objects
    clean_user(objects)




def clean_user(objects: List[Any]):
    api_manager = ApiManager(objects)
    for obj in objects[:]:
        if isinstance(obj, CreateUserResponse):
            api_manager.admin_steps.delete_user(obj.id)
        else:
            logging.warning(f"Error in delete user_id: {type(obj)}")

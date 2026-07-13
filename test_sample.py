import pytest
from sample import add,subtract

def test_add():
    assert add(2,3)==5

def test_add_alpha_num():
    assert add(2,'3')==None

def test_subtract():
    assert subtract(5,3)==2


@pytest.fixture
def numbers():
    return [1,2,3]

def test_length_numbers(numbers):
    assert len(numbers)==3

def test_first_element(numbers):
    assert numbers[0]==1

@pytest.fixture(scope="module")
def sample_data():
    return {"name": "John", "age": 30}

def test_sample_data(sample_data):
    assert sample_data["name"]=="John"
    assert sample_data["age"]==30  



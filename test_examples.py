import pytest
@pytest.fixture
def numere():
    return [1, 2, 3, 4]
def test_suma_listei(numere):
    assert sum(numere) == 10
def test_maxim(numere):
    assert max(numere) == 4


def adunare(a, b):
    return a + b


@pytest.mark.parametrize("a, b, rezultat", [
    (2, 3, 5),
    (10, 5, 15),
    (0, 0, 0)
])
def test_adunare(a, b, rezultat):
    assert adunare(a, b) == rezultat


from unittest.mock import mock_open, patch
def citeste_config():
    with open("config.json", "r") as f:
        return f.read()
@patch("builtins.open", new_callable=mock_open, read_data='{"debug": true}')
def test_citeste_config(mock_file):
    result = citeste_config()
    assert result == '{"debug": true}'


import logging
logger = logging.getLogger(__name__)
def test_logging_example():
    logger.info("Acesta este un mesaj de logging.")
    assert 2 + 2 == 4

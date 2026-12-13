
import pytest

from jenkins_python_demo import add, greet


def test_greet():
    assert greet("Jenkins") == "Hello, Jenkins! Welcome to Python Jenkins."


def test_add():
    assert add(10, 20) == 30


def test_empty_name():
    with pytest.raises(ValueError):
        greet("   ")

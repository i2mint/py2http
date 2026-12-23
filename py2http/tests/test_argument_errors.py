"""A call with a missing or an unknown argument is the client's error: 400, naming it."""

from py2http import mk_app
from py2http.schema_tools import mk_input_schema_from_func, validate_input
from py2http.tests.utils_for_testing import call_wsgi

import pytest
from i2.errors import InputError


def add(a, b: float = 0.0):
    return a + b


def test_missing_argument_is_400_naming_it():
    status, body = call_wsgi(mk_app([add]), "/add", {"b": 2})
    assert status.startswith("400")
    assert "'a'" in body["error"]


def test_unknown_argument_is_400_naming_it():
    status, body = call_wsgi(mk_app([add]), "/add", {"a": 1, "c": 2})
    assert status.startswith("400")
    assert "'c'" in body["error"]


def test_good_call_still_works():
    status, body = call_wsgi(mk_app([add]), "/add", {"a": 1, "b": 2})
    assert status.startswith("200") and body == 3


def test_a_type_error_inside_the_function_stays_a_server_error():
    def boom(a):
        return a + "x"

    status, _ = call_wsgi(mk_app([boom]), "/boom", {"a": 1})
    assert status.startswith("500")


def test_validate_input_reads_the_required_list_of_the_schema():
    schema = mk_input_schema_from_func(add)
    with pytest.raises(InputError, match='"a" is missing'):
        validate_input({"b": 2.0}, schema)
    validate_input({"a": 1}, schema)

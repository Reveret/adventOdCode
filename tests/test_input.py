from unittest.mock import patch

from aoc.input import get_input


def test_get_input_delegates_year_and_day():
    with patch("aoc.input.get_data", return_value="example\n") as get_data:
        assert get_input(2026, 1) == "example\n"

    get_data.assert_called_once_with(year=2026, day=1)

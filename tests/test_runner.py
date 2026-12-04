from unittest.mock import patch

from aoc.runner import run


def test_run_loads_input_and_prints_both_parts(capsys):
    with (
        patch("aoc.runner.get_input", return_value="input"),
        patch("aoc.runner.import_module") as import_module,
    ):
        import_module.return_value.part1.return_value = 10
        import_module.return_value.part2.return_value = 20

        run(2026, 1)

    import_module.assert_called_once_with("solutions.y2026.day01")
    import_module.return_value.part1.assert_called_once_with("input")
    import_module.return_value.part2.assert_called_once_with("input")
    assert capsys.readouterr().out == "Teil 1: 10\nTeil 2: 20\n"

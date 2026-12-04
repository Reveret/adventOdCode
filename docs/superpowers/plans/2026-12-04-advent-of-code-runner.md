# Advent of Code Runner Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a minimal Python project that fetches Advent of Code inputs through `advent-of-code-data`, provides reusable `part1`/`part2` solution functions for 2026 day 1, and documents setup and usage.

**Architecture:** Keep Advent of Code authentication, downloading, and caching in the public `advent-of-code-data` package. Keep the day solution pure and testable by passing input text into `part1` and `part2`; provide a small CLI runner that imports a requested `solutions.yYYYY.dayDD` module and executes both parts.

**Tech Stack:** Python 3.11+, `advent-of-code-data`, `pytest`, standard-library `argparse` and `importlib`.

---

### Task 1: Add project dependency and package layout

**Files:**
- Create: `pyproject.toml`
- Create: `aoc/__init__.py`
- Create: `solutions/__init__.py`
- Create: `solutions/y2026/__init__.py`

- [ ] **Step 1: Add the project metadata and dependencies**

Create `pyproject.toml`:

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"

[project]
name = "advent-of-code-solutions"
version = "0.1.0"
description = "Personal Advent of Code solutions"
requires-python = ">=3.11"
dependencies = [
    "advent-of-code-data>=2.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
]

[tool.setuptools.packages.find]
include = ["aoc*", "solutions*"]
```

- [ ] **Step 2: Create importable package markers**

Create empty `aoc/__init__.py`, `solutions/__init__.py`, and `solutions/y2026/__init__.py`. This makes the runner's import path explicit and compatible with a normal editable install.

- [ ] **Step 3: Install the declared dependencies**

Run:

```bash
python3 -m pip install -e ".[dev]"
```

Expected: the local project and `advent-of-code-data` install successfully.

- [ ] **Step 4: Commit the project foundation**

```bash
git add pyproject.toml aoc/__init__.py solutions/__init__.py solutions/y2026/__init__.py
git commit -m "chore: add Advent of Code project foundation

Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
```

### Task 2: Implement the reusable input helper

**Files:**
- Create: `aoc/input.py`
- Test: `tests/test_input.py`

- [ ] **Step 1: Write the test for the helper delegation**

Create `tests/test_input.py`:

```python
from unittest.mock import patch

from aoc.input import get_input


def test_get_input_delegates_year_and_day():
    with patch("aoc.input.get_data", return_value="example\n") as get_data:
        assert get_input(2026, 1) == "example\n"

    get_data.assert_called_once_with(year=2026, day=1)
```

- [ ] **Step 2: Run the focused test and verify it fails**

Run:

```bash
pytest tests/test_input.py -q
```

Expected: FAIL because `aoc.input` does not exist yet.

- [ ] **Step 3: Implement the helper**

Create `aoc/input.py`:

```python
from aocd import get_data


def get_input(year: int, day: int) -> str:
    """Return the authenticated, cached Advent of Code input."""
    return get_data(year=year, day=day)
```

- [ ] **Step 4: Run the focused test and verify it passes**

Run:

```bash
pytest tests/test_input.py -q
```

Expected: PASS.

- [ ] **Step 5: Commit the input helper**

```bash
git add aoc/input.py tests/test_input.py
git commit -m "feat: add Advent of Code input helper

Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
```

### Task 3: Add the day 1 solution module

**Files:**
- Create: `solutions/y2026/day01.py`
- Test: `tests/test_day01.py`

- [ ] **Step 1: Write the example-driven tests**

Create `tests/test_day01.py`:

```python
from solutions.y2026.day01 import part1, part2


EXAMPLE = """\
1
2
3
"""


def test_part1_is_ready_for_the_day_1_input():
    assert part1(EXAMPLE) is None


def test_part2_is_ready_for_the_day_1_input():
    assert part2(EXAMPLE) is None
```

These tests deliberately establish the initial callable interface without inventing a puzzle algorithm before the actual 2026 puzzle is available.

- [ ] **Step 2: Run the focused tests and verify they fail**

Run:

```bash
pytest tests/test_day01.py -q
```

Expected: FAIL because `solutions.y2026.day01` does not exist yet.

- [ ] **Step 3: Implement the day 1 module skeleton**

Create `solutions/y2026/day01.py`:

```python
def part1(data: str) -> int | None:
    """Solve part 1 for the 2026 day 1 input."""
    return None


def part2(data: str) -> int | None:
    """Solve part 2 for the 2026 day 1 input."""
    return None
```

The actual puzzle logic is intentionally left for the day the puzzle is released; the module is immediately importable by the runner.

- [ ] **Step 4: Run the focused tests and verify they pass**

Run:

```bash
pytest tests/test_day01.py -q
```

Expected: PASS.

- [ ] **Step 5: Commit the day 1 skeleton**

```bash
git add solutions/y2026/day01.py tests/test_day01.py
git commit -m "feat: scaffold 2026 day 1 solution

Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
```

### Task 4: Implement the command-line runner

**Files:**
- Create: `aoc/runner.py`
- Test: `tests/test_runner.py`

- [ ] **Step 1: Write runner tests for dispatch and output**

Create `tests/test_runner.py`:

```python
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
```

- [ ] **Step 2: Run the focused test and verify it fails**

Run:

```bash
pytest tests/test_runner.py -q
```

Expected: FAIL because `aoc.runner` does not exist yet.

- [ ] **Step 3: Implement runner dispatch and argument parsing**

Create `aoc/runner.py`:

```python
import argparse
from importlib import import_module

from aoc.input import get_input


def run(year: int, day: int) -> None:
    module = import_module(f"solutions.y{year}.day{day:02d}")
    data = get_input(year, day)
    print(f"Teil 1: {module.part1(data)}")
    print(f"Teil 2: {module.part2(data)}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run an Advent of Code solution."
    )
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, choices=range(1, 26))
    args = parser.parse_args()
    run(args.year, args.day)


if __name__ == "__main__":
    main()
```

- [ ] **Step 4: Run all tests**

Run:

```bash
pytest -q
```

Expected: all tests pass.

- [ ] **Step 5: Commit the runner**

```bash
git add aoc/runner.py tests/test_runner.py
git commit -m "feat: add Advent of Code solution runner

Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
```

### Task 5: Document setup, authentication, and daily usage

**Files:**
- Modify: `README.md`
- Create: `.gitignore`

- [ ] **Step 1: Add local-secret and generated-input ignores**

Create `.gitignore`:

```gitignore
__pycache__/
.pytest_cache/
*.egg-info/
.venv/
.env
```

Do not ignore `inputs/` unless the implementation adds a project-local cache; `advent-of-code-data` caches authenticated inputs outside the repository by default.

- [ ] **Step 2: Replace the placeholder README with setup instructions**

Document:

1. Python 3.11 or newer.
2. Installation with `python3 -m venv .venv`, activation, and `python -m pip install -e ".[dev]"`.
3. Session-cookie setup using `AOC_SESSION` or `~/.config/aocd/token`, with a warning never to commit or share the cookie.
4. Running `python -m aoc.runner 2026 1`.
5. Creating a new module at `solutions/y2026/day02.py` with `part1(data)` and `part2(data)`.
6. Running tests with `pytest`.
7. Explaining that both puzzle parts use the same downloaded input.
8. Explaining that day 1 currently contains a skeleton and should be filled in after the puzzle text is available.

- [ ] **Step 3: Verify the documented commands**

Run:

```bash
python -m aoc.runner --help
pytest -q
git diff --check
```

Expected: help output is shown, all tests pass, and `git diff --check` reports no whitespace errors. Do not run the real runner without an authenticated session cookie.

- [ ] **Step 4: Commit documentation**

```bash
git add README.md .gitignore
git commit -m "docs: explain Advent of Code setup and usage

Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>"
```

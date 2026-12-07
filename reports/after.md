# Локальный прогон после исправлений

Запустил `bash scripts/check.sh` на Python 3.12.16 и Temurin 21.0.13. Путь до проекта сокращен.

`Python 3.12.16`

## Black

```text
$ python -m black --check --diff --quiet --workers 1 src tests vulture_whitelist.py
```

Код возврата: 0

## Flake8

```text
$ python -m flake8 src --jobs=1 --extend-ignore=CCR001
```

Код возврата: 0

## Когнитивная сложность

```text
$ python -m flake8 src --jobs=1 --select=CCR001 --max-cognitive-complexity=7
```

Код возврата: 0

## Pyrefly

```text
$ pyrefly check
 INFO Checking project configured at `pyrefly.toml`
 INFO 0 errors
```

Код возврата: 0

## Vulture

```text
$ python -m vulture src vulture_whitelist.py
```

Код возврата: 0

## Bandit

```text
$ python -m bandit -r src
[main]  INFO    profile include tests: None
[main]  INFO    profile exclude tests: None
[main]  INFO    cli include tests: None
[main]  INFO    cli exclude tests: None
[main]  INFO    running on Python 3.12.16
Run started:2026-12-07 17:46:15.699876

Test results:
    No issues identified.

Code scanned:
    Total lines of code: 664
    Total lines skipped (#nosec): 0
    Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
    Total issues (by severity):
        Undefined: 0
        Low: 0
        Medium: 0
        High: 0
    Total issues (by confidence):
        Undefined: 0
        Low: 0
        Medium: 0
        High: 0
Files skipped (0):
```

Код возврата: 0

## Pytest

```text
$ python -m pytest -q
.......................................................................  [100%]
71 passed in 2.11s
```

Код возврата: 0


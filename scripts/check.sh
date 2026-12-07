#!/usr/bin/env bash
set -euo pipefail

report=${1:-static-analysis-report.md}
export NO_COLOR=1

printf '# Результаты проверок\n\n' > "$report"
printf '`%s`\n\n' "$(python --version)" >> "$report"

run_check() {
    local title=$1
    shift
    local status=0

    {
        printf '## %s\n\n' "$title"
        printf '```text\n'
        printf '$'
        printf ' %q' "$@"
        printf '\n'
    } >> "$report"

    if "$@" 2>&1 | expand -t 4 | tee -a "$report"; then
        status=0
    else
        status=$?
    fi

    printf '```\n\nКод возврата: %s\n\n' "$status" >> "$report"
    return "$status"
}

run_check Black python -m black --check --diff --quiet --workers 1 src tests vulture_whitelist.py
run_check Flake8 python -m flake8 src --jobs=1 --extend-ignore=CCR001
run_check 'Когнитивная сложность' python -m flake8 src --jobs=1 --select=CCR001 --max-cognitive-complexity=7
run_check Pyrefly pyrefly check
run_check Vulture python -m vulture src vulture_whitelist.py
run_check Bandit python -m bandit -r src
run_check Pytest python -m pytest -q

# Дополнительные проверки tests/

Разбор замечаний находится в [REPORT.md](../REPORT.md).

Команда `python -m vulture tests` вернула код 3 и выдала 117 замечаний. Фрагмент вывода.

```text
tests/ru/hse/client/TestServerClientSystem.py:29: unused method 'server_for_tests' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:48: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:282: unused variable 'manager' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:183: unused attribute 'activeSession' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:135: unused attribute 'side_effect' (60% confidence)
```

Команда `python -m bandit -r tests` вернула код 1. По одному примеру на правило и число замечаний.

```text
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
>> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
>> Issue: [B607:start_process_with_partial_path] Starting a process with a partial executable path
```

- `B101`: 142
- `B105`: 33
- `B311`: 2
- `B404`: 1
- `B603`: 1
- `B607`: 1

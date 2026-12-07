# Вывод до исправлений

Сначала проверил исходники как они были выданы. Затем вернул только отступ у `call_register` на отдельной копии и повторил проверки. Для отдельного прогона Pyrefly на этой копии также исправил имя ключа в конфиге. В выводе убраны абсолютные пути проекта и декоративные символы.

## Black на исходной версии (код 123)

````text
error: cannot format src/ru/hse/client/AccountManager.py: unindent does not match any outer indentation level (<tokenize>, line 117)
12 files would be reformatted, 4 files would be left unchanged, 1 file would fail to reformat.
````

## Black после правки отступа (код 1)

````text
--- src/ru/hse/Account.py 2026-11-30 05:26:14+00:00
+++ src/ru/hse/Account.py 2026-12-07 13:07:19.769648+00:00
@@ -86,6 +86,6 @@
                 return OperationResponse(OperationResponse.SUCCEED, response.body)
 
         return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
 
     def init_data_storage(self, accounts_data):
-        self.storage = accounts_data
\ No newline at end of file
+        self.storage = accounts_data
would reformat src/ru/hse/Account.py
--- src/ru/hse/IAccountDataSource.py  2026-09-23 11:04:34+00:00
+++ src/ru/hse/IAccountDataSource.py  2026-12-07 13:07:19.775821+00:00
@@ -12,6 +12,6 @@

Oh no!
13 files would be reformatted, 4 files would be left unchanged.
````

## Flake8 на исходной версии (синтаксис)

````text
src/ru/hse/client/AccountManager.py:117:75: E999 IndentationError: unindent does not match any outer indentation level
````

## Flake8 после правки отступа (код 1)

````text
src/ru/hse/Account.py:1:1: F401 'string' imported but unused
src/ru/hse/Account.py:15:13: F821 undefined name 'random'
src/ru/hse/Account.py:91:37: W292 no newline at end of file
src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file
src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file
src/ru/hse/OperationException.py:9:34: W292 no newline at end of file
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused
src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src/ru/hse/OperationResponse.py:67:89: E501 line too long (93 > 88 characters)
src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src/ru/hse/OperationResponse.py:130:89: E501 line too long (102 > 88 characters)
src/ru/hse/OperationResponse.py:131:89: E501 line too long (125 > 88 characters)
src/ru/hse/OperationResponse.py:132:89: E501 line too long (103 > 88 characters)
src/ru/hse/OperationResponse.py:133:89: E501 line too long (93 > 88 characters)
src/ru/hse/OperationResponse.py:134:89: E501 line too long (107 > 88 characters)
src/ru/hse/OperationResponse.py:136:89: E501 line too long (89 > 88 characters)
src/ru/hse/OperationResponse.py:137:89: E501 line too long (101 > 88 characters)
src/ru/hse/OperationResponse.py:138:89: E501 line too long (107 > 88 characters)
src/ru/hse/OperationResponse.py:139:89: E501 line too long (100 > 88 characters)
src/ru/hse/OperationResponse.py:140:89: E501 line too long (105 > 88 characters)
src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file
src/ru/hse/client/AccountManager.py:1:1: F401 'atexit' imported but unused
src/ru/hse/client/AccountManager.py:2:1: F401 'threading' imported but unused
src/ru/hse/client/AccountManager.py:4:1: F401 'collections' imported but unused
src/ru/hse/client/AccountManager.py:5:1: F401 'typing.Dict' imported but unused
src/ru/hse/client/AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
src/ru/hse/client/AccountManager.py:19:89: E501 line too long (93 > 88 characters)
src/ru/hse/client/AccountManager.py:34:89: E501 line too long (97 > 88 characters)
src/ru/hse/client/AccountManager.py:36:89: E501 line too long (93 > 88 characters)
src/ru/hse/client/AccountManager.py:42:89: E501 line too long (112 > 88 characters)
src/ru/hse/client/AccountManager.py:48:89: E501 line too long (120 > 88 characters)
src/ru/hse/client/AccountManager.py:65:89: E501 line too long (115 > 88 characters)
src/ru/hse/client/AccountManager.py:70:89: E501 line too long (112 > 88 characters)
src/ru/hse/client/AccountManager.py:76:89: E501 line too long (153 > 88 characters)
src/ru/hse/client/AccountManager.py:88:59: E225 missing whitespace around operator
src/ru/hse/client/AccountManager.py:94:89: E501 line too long (115 > 88 characters)
src/ru/hse/client/AccountManager.py:114:89: E501 line too long (102 > 88 characters)
src/ru/hse/client/AccountManager.py:115:89: E501 line too long (90 > 88 characters)
src/ru/hse/client/AccountManager.py:135:89: E501 line too long (102 > 88 characters)
src/ru/hse/client/AccountManager.py:136:89: E501 line too long (90 > 88 characters)
src/ru/hse/client/AccountManager.py:142:89: E501 line too long (98 > 88 characters)
src/ru/hse/client/AccountManager.py:151:89: E501 line too long (98 > 88 characters)
src/ru/hse/client/AccountManager.py:155:89: E501 line too long (112 > 88 characters)
src/ru/hse/client/AccountManager.py:159:89: E501 line too long (109 > 88 characters)
src/ru/hse/client/AccountManager.py:174:89: E501 line too long (121 > 88 characters)
src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'
src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2)
src/ru/hse/client/ApiClient.py:69:89: E501 line too long (111 > 88 characters)
src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace
src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file
src/ru/hse/client/Client.py:103:28: W292 no newline at end of file
````

## Когнитивная сложность после правки отступа (код 1)

````text
src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
````

## Pyrefly с исходным конфигом (код 1)

````text
INFO Checking project configured at `pyrefly.toml`
ERROR pyrefly.toml: TOML parse error at line 1, column 1
  |
1 | project-includes = ["src"]
  | ^
unknown variant `bad-override-param-name`, expected one of `abstract-method-call`, `annotation-mismatch`, `assert-type`, `bad-argument-count`, `bad-argument-type`, `bad-assignment`, `bad-class-definition`, `bad-context-manager`, `bad-function-definition`, `bad-index`, `bad-instantiation`, `bad-keyword-argument`, `bad-match`, `bad-override`, `bad-param-name-override`, `bad-raise`, `bad-return`, `bad-specialization`, `bad-typed-dict`, `bad-typed-dict-key`, `bad-unpacking`, `deprecated`, `implicit-abstract-class`, `implicit-any`, `implicit-import`, `implicitly-defined-attribute`, `inconsistent-inheritance`, `inconsistent-overload`, `internal-error`, `invalid-annotation`, `invalid-argument`, `invalid-decorator`, `invalid-inheritance`, `invalid-literal`, `invalid-overload`, `invalid-param-spec`, `invalid-self-type`, `invalid-super-call`, `invalid-syntax`, `invalid-type-alias`, `invalid-type-var`, `invalid-type-var-tuple`, `invalid-yield`, `missing-argument`, `missing-attribute`, `missing-import`, `missing-module-attribute`, `missing-source`, `missing-source-for-stubs`, `no-access`, `no-matching-overload`, `not-a-type`, `not-async`, `not-callable`, `not-iterable`, `open-unpacking`, `parse-error`, `protocol-implicitly-defined-attribute`, `read-only`, `redefinition`, `redundant-cast`, `redundant-condition`, `reveal-type`, `unbound-name`, `unexpected-keyword`, `unexpected-positional-argument`, `unknown-name`, `unsupported`, `unsupported-delete`, `unsupported-operation`, `untyped-import`, `unused-coroutine`

Fatal configuration error
````

## Pyrefly после правки ключа конфига (код 1)

````text
INFO Checking project configured at `pyrefly.toml`
ERROR Could not find name `random` [unknown-name]
  --> src/ru/hse/Account.py:15:13
   |
15 |         r = random.Random(hash(login))
   |             ^^^^^^
   |
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src/ru/hse/Account.py:17:13
   |
17 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
   |
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
  (key: SupportsIndex, value: None, /) -> None [closest match]
  (key: slice[Any, Any, Any], value: Iterable[None], /) -> None
ERROR Expected a callable, got `str` [not-callable]
   --> src/ru/hse/OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
    |
ERROR `OperationResponse` is not assignable to attribute `ACCOUNT_MANAGER_RESPONSE` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:130:46
    |
130 | OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(OperationResponse.ALREADY_LOGGED, None)
    |                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `NO_USER_INCORRECT_PASSWORD_RESPONSE` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:131:57
    |
131 | OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
    |                                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `UNDEFINED_ERROR_RESPONSE` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:132:46
    |
132 | OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(OperationResponse.UNDEFINED_ERROR, None)
    |                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `NOT_LOGGED_RESPONSE` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:133:41
    |
133 | OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED, None)
    |                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `INCORRECT_SESSION_RESPONSE` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:134:48
    |
134 | OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
    |                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `SUCCEED_RESPONSE` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:135:38
    |
135 | OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED, None)
    |                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `NO_MONEY_RESPONSE` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:136:39
    |
136 | OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY, None)
    |                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `ENCODING_ERROR_RESPONSE` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:137:45
    |
137 | OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(OperationResponse.ENCODING_ERROR, None)
    |                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `ALREADY_INITIATED_RESPONSE` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:138:48
    |
138 | OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(OperationResponse.ALREADY_INITIATED, None)
    |                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `NULL_ARGUMENT_EXCEPTION` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:139:45
    |
139 | OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(OperationResponse.NULL_ARGUMENT, None)
    |                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `CONNECTION_ERROR_RESPONSE` with type `None` [bad-assignment]
   --> src/ru/hse/OperationResponse.py:140:47
    |
140 | OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(OperationResponse.CONNECTION_ERROR, None)
    |                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src/ru/hse/client/AccountManager.py:52:50
   |
52 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
   |
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src/ru/hse/client/AccountManager.py:65:106
   |
65 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
   |
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
  --> src/ru/hse/client/AccountManager.py:80:47
   |
80 |             response = self.call_login(login, hashed)
   |                                               ^^^^^^
   |
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src/ru/hse/client/AccountManager.py:94:106
   |
94 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
   |
ERROR `int` is not assignable to attribute `active_session` with type `None` [bad-assignment]
   --> src/ru/hse/client/AccountManager.py:104:42
    |
104 |                 account.active_session = answer
    |                                          ^^^^^^
    |
ERROR `int` is not assignable to attribute `active_session` with type `None` [bad-assignment]
   --> src/ru/hse/client/AccountManager.py:124:42
    |
124 |                 account.active_session = answer
    |                                          ^^^^^^
    |
ERROR Argument `None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src/ru/hse/client/AccountManager.py:142:70
    |
142 |         response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
    |                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src/ru/hse/client/AccountManager.py:174:63
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src/ru/hse/client/AccountManager.py:174:64
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                ^^^^
    |
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src/ru/hse/client/AccountManager.py:174:107
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                                                           ^^^^
    |
ERROR Could not find name `timeout` [unknown-name]
  --> src/ru/hse/client/ApiClient.py:31:16
   |
31 |             if timeout == -999:
   |                ^^^^^^^
   |
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `float` in function `time.sleep` [bad-argument-type]
  --> src/ru/hse/client/ApiClient.py:33:28
   |
33 |                 time.sleep("5")
   |                            ^^^
   |
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-param-name-override]
  --> src/ru/hse/client/ApiClient.py:41:9
   |
41 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
   |
  Got parameter name `amount`, expected `balance`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src/ru/hse/client/Client.py:23:19
   |
23 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src/ru/hse/client/Client.py:40:19
   |
40 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src/ru/hse/client/Client.py:58:19
   |
58 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
 INFO 30 errors
````

## Vulture после правки отступа (код 3)

````text
src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
src/ru/hse/client/AccountManager.py:1: unused import 'atexit' (90% confidence)
src/ru/hse/client/AccountManager.py:5: unused import 'Dict' (90% confidence)
src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
````

## Bandit после правки отступа (код 1)

````text
[main]  INFO    profile include tests: None
[main]  INFO    profile exclude tests: None
[main]  INFO    cli include tests: None
[main]  INFO    cli exclude tests: None
[main]  INFO    running on Python 3.12.16
Run started:2026-12-07 13:07:21.031218

Test results:
>> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
   Severity: Low   Confidence: High
   CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_calls.html#b311-random
   Location: src/ru/hse/Account.py:15:12
14
15          r = random.Random(hash(login))
16          for i in range(len(self._private_key)):

--------------------------------------------------
>> Issue: [B403:blacklist] Consider possible security implications associated with pickle module.
   Severity: Low   Confidence: High
   CWE: CWE-502 (https://cwe.mitre.org/data/definitions/502.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_imports.html#b403-import-pickle
   Location: src/ru/hse/OperationResponse.py:2:0
1   import base64
2   import pickle
3   from typing import Any, Optional, Union

--------------------------------------------------
>> Issue: [B107:hardcoded_password_default] Possible hardcoded password: ''
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b107_hardcoded_password_default.html
   Location: src/ru/hse/client/AccountManager.py:29:4
28      @staticmethod
29      def get_encoded_password(password: str = "") -> Optional[str]:
30          return f"encoded_{password}" if password else None
31

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: src/ru/hse/client/AccountManager.py:98:8
97      def call_register(self, login: str, password: str) -> OperationResponse:
98          assert self.server_auth_data is not None
99          response = self.server_auth_data.register(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: src/ru/hse/client/AccountManager.py:118:8
117     def call_login(self, login: str, password: str) -> OperationResponse:
118         assert self.server_auth_data is not None
119         response = self.server_auth_data.login(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b101_assert_used.html
   Location: src/ru/hse/client/AccountManager.py:139:8
138     def call_logout(self, account: Account) -> OperationResponse:
139         assert self.server_auth_data is not None
140         if not account.get_active_session():

--------------------------------------------------
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: src/ru/hse/client/ApiClient.py:4:0
3
4   import subprocess
5   import requests

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:25:23
24          try:
25              response = requests.post(
26                  f"{self.connection_uri}/account/withdraw",
27                  json=json_body,
28                  headers=headers
29              )
30              response.raise_for_status()

--------------------------------------------------
>> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
   Severity: High   Confidence: High
   CWE: CWE-295 (https://cwe.mitre.org/data/definitions/295.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b501_request_with_no_cert_validation.html
   Location: src/ru/hse/client/ApiClient.py:53:23
52                  headers=headers,
53                  verify=False,
54              )
55              response.raise_for_status()
56              return OperationResponse.from_string(response.text)
57          except requests.ConnectionError as ce:
58              return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
59          except Exception as e:

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:49:23
48          try:
49              response = requests.post(
50                  f"{self.connection_uri}/account/deposit",
51                  json=json_body,
52                  headers=headers,
53                  verify=False,
54              )
55              response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:69:23
68          try:
69              response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
70              response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:81:23
80          try:
81              response = requests.post(
82                  f"{self.connection_uri}/register",
83                  json=data,
84                  headers=headers
85              )
86              response.raise_for_status()

--------------------------------------------------
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Severity: High   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b602_subprocess_popen_with_shell_equals_true.html
   Location: src/ru/hse/client/ApiClient.py:94:15
93      def ping_server(self, host: str):
94          return subprocess.Popen(f"ping -1 {host}", shell=True)
95

--------------------------------------------------
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Severity: High   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b602_subprocess_popen_with_shell_equals_true.html
   Location: src/ru/hse/client/ApiClient.py:97:15
96      def ping(self, host: str, retry_count: int) -> bool:
97          proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
98          return proc.wait() == 0

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:105:23
104         try:
105             response = requests.post(
106                 f"{self.connection_uri}/login",
107                 json=data,
108                 headers=headers
109             )
110

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.8.6/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:125:23
124         try:
125             response = requests.post(
126                 f"{self.connection_uri}/account/logout",
127                 json=json_body,
128                 headers=headers
129             )
130

--------------------------------------------------

Code scanned:
    Total lines of code: 607
    Total lines skipped (#nosec): 0
    Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
    Total issues (by severity):
        Undefined: 0
        Low: 7
        Medium: 6
        High: 3
    Total issues (by confidence):
        Undefined: 0
        Low: 6
        Medium: 1
        High: 9
Files skipped (0):
````

## Pytest на исходной версии (код 2, фрагмент)

````text
E   IndentationError: unindent does not match any outer indentation level
!!!!!!!!!!!!!!!!!!! Interrupted: 4 errors during collection !!!!!!!!!!!!!!!!!!!!
4 errors in 0.25s
````

## Pytest после правки отступа, только тесты с моками (код 1, фрагмент)

````text
E   NameError: name 'random' is not defined. Did you forget to import 'random'
58 failed, 11 passed, 2 deselected in 0.86s
````

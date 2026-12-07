# Client зовут тесты, а проверка vulture для src не видит tests.
from ru.hse.client.Client import Client
from ru.hse.IAuthorizationSource import IAuthorizationSource

Client
Client.get_account_manager
# Публичный метод интерфейса для проверки доступности хоста.
IAuthorizationSource.ping

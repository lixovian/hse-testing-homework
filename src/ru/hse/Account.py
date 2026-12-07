from collections.abc import Callable

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login: str):
        self.storage: IAccountDataSource | None = None
        self.login = login
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> int | None:
        return self.active_session

    def withdraw(self, amount: float) -> OperationResponse:
        return self._balance_operation(
            lambda storage, session: storage.withdraw(self.login, session, amount),
            balance_codes=(OperationResponse.SUCCEED, OperationResponse.NO_MONEY),
            accepts_incorrect_session=True,
        )

    def deposit(self, amount: float) -> OperationResponse:
        return self._balance_operation(
            lambda storage, session: storage.deposit(self.login, session, amount),
        )

    def get_balance(self) -> OperationResponse:
        return self._balance_operation(
            lambda storage, session: storage.get_balance(self.login, session),
            accepts_incorrect_session=True,
        )

    def _balance_operation(
        self,
        operation: Callable[[IAccountDataSource, int], OperationResponse],
        *,
        balance_codes: tuple[int, ...] = (OperationResponse.SUCCEED,),
        accepts_incorrect_session: bool = False,
    ) -> OperationResponse:
        storage = self.storage
        session = self.active_session
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = operation(storage, session)
        if response.code == OperationResponse.UNDEFINED_ERROR:
            return response
        error_responses = {
            OperationResponse.CONNECTION_ERROR: (
                OperationResponse.CONNECTION_ERROR_RESPONSE
            ),
            OperationResponse.NOT_LOGGED: OperationResponse.NOT_LOGGED_RESPONSE,
        }
        if accepts_incorrect_session:
            error_responses[OperationResponse.INCORRECT_SESSION] = (
                OperationResponse.INCORRECT_SESSION_RESPONSE
            )
        if response.code in error_responses:
            return error_responses[response.code]
        if response.code in balance_codes and isinstance(response.body, float):
            return OperationResponse(response.code, response.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def init_data_storage(self, accounts_data: IAccountDataSource | None) -> None:
        self.storage = accounts_data

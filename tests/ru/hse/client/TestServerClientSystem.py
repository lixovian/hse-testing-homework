import os
import time
import pytest
from subprocess import Popen, PIPE, TimeoutExpired
from pathlib import Path
from random import randint
from uuid import uuid4

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client


def _wait_for_server():
    api = ApiClient("http://127.0.0.1:7000")
    login = f"ready_{uuid4().hex}"
    deadline = time.monotonic() + 12
    while time.monotonic() < deadline:
        response = api.register(login, "test-password")
        if response.code == OperationResponse.SUCCEED:
            # The first session can be 0. Keep it out of the test cases.
            api.logout(login, response.body)
            return
        time.sleep(0.1)
    raise RuntimeError("Java server did not start in time")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield "external-server"
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"
        jar_path = server_dir / "HomeTask04Java.jar"

        process = Popen(
            ["java", "-jar", str(jar_path)],
            cwd=tmp_path_factory.mktemp("bank_server"),
            stdout=PIPE,
            stderr=PIPE,
            text=True,
        )

        try:
            _wait_for_server()
            yield "local-server"
        finally:
            process.terminate()
            try:
                process.communicate(timeout=5)
            except TimeoutExpired:
                process.kill()
                process.communicate()

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        # arrange
        rand_value = randint(0, 2000)
        login = f"loginRegisterCorrect_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = randint(0, 2000)
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session

        self.client.logout(account)

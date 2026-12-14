"""Fixtures for the integration test: Home Assistant from docker-compose.yml via pytest-docker."""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest
import requests

ROOT = Path(__file__).resolve().parents[2]
PROJECT_NAME = "omie-integration-test"
SERVICE = "home-assistant"


def compose_files() -> list[str]:
    return [
        str(ROOT / "docker-compose.yml"),
        str(ROOT / "tests/integration/compose.yaml"),
    ]


@pytest.fixture(scope="session")
def docker_compose_file() -> list[str]:
    return compose_files()


@pytest.fixture(scope="session")
def docker_compose_project_name() -> str:
    return PROJECT_NAME


@pytest.fixture(scope="session")
def ha_url(docker_ip: str, docker_services) -> str:
    """Base URL of Home Assistant; `up --wait` has already waited for the healthcheck."""
    return f"http://{docker_ip}:{docker_services.port_for(SERVICE, 8123)}"


@pytest.fixture(scope="session")
def ha(ha_url: str) -> requests.Session:
    """A session authenticated as a freshly onboarded owner user."""
    client_id = f"{ha_url}/"
    session = requests.Session()

    user = session.post(
        f"{ha_url}/api/onboarding/users",
        json={
            "client_id": client_id,
            "name": "Integration Test",
            "username": "integration-test",
            "password": "integration-test-password",
            "language": "en",
        },
    )
    user.raise_for_status()
    tokens = session.post(
        f"{ha_url}/auth/token",
        data={
            "grant_type": "authorization_code",
            "code": user.json()["auth_code"],
            "client_id": client_id,
        },
    )
    tokens.raise_for_status()

    session.headers["Authorization"] = f"Bearer {tokens.json()['access_token']}"
    return session


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach the Home Assistant logs to the report of a failed test."""
    report = yield
    if report.failed:
        cmd = ["docker", "compose", "-p", PROJECT_NAME]
        for f in compose_files():
            cmd += ["-f", f]
        logs = subprocess.run(
            [*cmd, "logs", "--no-color", "--tail", "200"],
            capture_output=True,
            text=True,
            check=False,
        )
        report.sections.append(("Home Assistant logs", logs.stdout + logs.stderr))
    return report

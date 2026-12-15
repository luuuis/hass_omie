# Contributing

## Setting up

This project uses [uv](https://docs.astral.sh/uv/) to manage Python and dependencies. With uv installed, run:

```sh
script/setup
```

This installs a matching Python version and the project dependencies into `.venv`, copies the OMIE client
([pyomie](https://github.com/luuuis/pyomie)) into `custom_components/omie/_vendor`, and sets up the
[pre-commit](https://pre-commit.com) hooks. To run the hooks against all files:

```sh
uv run pre-commit run --all-files
```

### The vendored pyomie

The copy of pyomie is included in releases but not checked in, and the integration doesn't load without it. Git hooks
update it after each pull or checkout. If you change the pyomie version in `pyproject.toml` yourself, run `uv lock` and
then `script/vendor`.

## Running Home Assistant locally

To try the integration in a local Home Assistant instance, run `docker compose up` after `script/setup` and open
http://localhost:9123.

## Testing

### Unit tests

The unit tests use [pytest-homeassistant](https://github.com/home-assistant/core/tree/dev/packages/pytest-homeassistant)
and don't access the network:

```sh
uv run --group test pytest tests/unit
```

### Integration tests

The integration tests run against the Home Assistant version in `docker-compose.yml`. They need Docker and internet
access:

```sh
uv run --only-group integration-test pytest -p no:pytest_homeassistant tests/integration
```

They start a throwaway Home Assistant container, add the integration and check that the sensors have a current price, as
well as prices for today and (after 14:00 CET) tomorrow.

`-p no:pytest_homeassistant` turns off the pytest plugin from the unit tests' dependencies, which blocks network access,
in case it is installed.

"""Config loading helpers."""

from dataclasses import dataclass
from typing import Any

from _pytest.fixtures import FixtureRequest


@dataclass
class RedisConfig:
    """Redis configuration options."""

    host: str
    port: int | None
    port_search_count: int
    username: str
    password: str
    exec: str
    timeout: int
    loglevel: str
    db_count: int
    save: str
    compression: bool
    rdbchecksum: bool
    syslog: bool
    decode: bool
    datadir: str
    modules: list[str]
    options: list[str]


def get_config(request: FixtureRequest) -> RedisConfig:
    """Return a RedisConfig with config options."""

    def get_conf_option(option: str) -> Any:
        option_name = "redis_" + option
        return request.config.getoption(option_name) or request.config.getini(option_name)

    port = get_conf_option("port")
    redis_modules = []
    if modules := get_conf_option("modules"):
        redis_modules = modules.split(",")
    return RedisConfig(
        host=get_conf_option("host"),
        port=int(port) if port else None,
        port_search_count=int(get_conf_option("port_search_count")),
        username=get_conf_option("username"),
        password=get_conf_option("password"),
        exec=get_conf_option("exec"),
        timeout=int(get_conf_option("timeout")),
        loglevel=get_conf_option("loglevel"),
        db_count=int(get_conf_option("db_count")),
        save=get_conf_option("save"),
        compression=bool(get_conf_option("compression")),
        rdbchecksum=bool(get_conf_option("rdbchecksum")),
        syslog=bool(get_conf_option("syslog")),
        decode=bool(get_conf_option("decode")),
        datadir=get_conf_option("datadir"),
        modules=redis_modules,
        options=get_conf_option("options") or [],
    )

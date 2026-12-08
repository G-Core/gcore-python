from __future__ import annotations

from typing import TYPE_CHECKING, Sequence, cast

from httpx import Timeout

from .._types import Query
from .._constants import DEFAULT_TIMEOUT

if TYPE_CHECKING:
    from .._client import Gcore, AsyncGcore

# the values that the API reads as true in a boolean query parameter
_TRUE_QUERY_VALUES = {"1", "on", "t", "true", "y", "yes"}

DRY_RUN_POLLING_ERROR = (
    "The *_and_poll helpers do not support a dry run, because a dry run starts no task. "
    "Call the method without `_and_poll` and pass `dry_run=True`."
)


def extract_timeout_value(timeout: float | Timeout | None) -> float:
    if isinstance(timeout, float):
        return timeout
    elif isinstance(timeout, Timeout):
        return cast(float, timeout.read)
    elif timeout is None:
        return cast(float, DEFAULT_TIMEOUT.read)
    raise ValueError(
        f"Expected a float or Timeout for timeout, but received {timeout!r}. If you want to use the default timeout, pass None."
    )


def _is_true(value: object) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, int):
        return value != 0
    if isinstance(value, str):
        return value.strip().lower() in _TRUE_QUERY_VALUES
    if isinstance(value, (list, tuple)):
        return any(_is_true(item) for item in cast("Sequence[object]", value))
    return False


def reject_dry_run(client: Gcore | AsyncGcore, extra_query: Query | None) -> None:
    """Raise before any request when the client or `extra_query` asks for a dry run."""
    query = {**client.default_query, **(extra_query or {})}
    if _is_true(query.get("dry_run")):
        raise ValueError(DRY_RUN_POLLING_ERROR)

"""Minimal client for the AnkiConnect add-on (https://foosoft.net/projects/anki-connect/).

Anki must be running with AnkiConnect installed; it listens on
http://localhost:8765 by default.

Example::

    from ankiconnect import invoke
    print(invoke("deckNames"))
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from typing import Any

ANKICONNECT_URL = "http://localhost:8765"
API_VERSION = 6


class AnkiConnectError(RuntimeError):
    """Raised when AnkiConnect is unreachable or returns an error."""


def request(action: str, **params: Any) -> dict:
    """Build the JSON payload for an AnkiConnect action."""
    return {"action": action, "params": params, "version": API_VERSION}


def invoke(action: str, **params: Any) -> Any:
    """Call an AnkiConnect action and return its ``result`` field."""
    payload = json.dumps(request(action, **params)).encode("utf-8")
    try:
        with urllib.request.urlopen(
                urllib.request.Request(ANKICONNECT_URL, payload)) as resp:
            response = json.load(resp)
    except urllib.error.URLError as e:
        raise AnkiConnectError(
            f"Could not reach AnkiConnect at {ANKICONNECT_URL}. "
            "Is Anki open with the AnkiConnect add-on installed?") from e

    if len(response) != 2:
        raise AnkiConnectError("response has an unexpected number of fields")
    if "error" not in response:
        raise AnkiConnectError("response is missing required error field")
    if "result" not in response:
        raise AnkiConnectError("response is missing required result field")
    if response["error"] is not None:
        raise AnkiConnectError(response["error"])
    return response["result"]

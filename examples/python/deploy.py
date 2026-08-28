"""Request a Deploy402 quote or free static preview."""

from __future__ import annotations

import json
import uuid
from urllib.request import Request, urlopen
from urllib.error import HTTPError

API_URL = "https://api.deploy402.com/v1/deployments"


def request_deployment(payload: dict, payment: str | None = None) -> dict:
    idempotency_key = str(uuid.uuid4())
    headers = {
        "Content-Type": "application/json",
        "Idempotency-Key": idempotency_key,
    }
    if payment:
        headers["PAYMENT"] = payment

    request = Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        response = urlopen(request)
    except HTTPError as error:
        return {"status": error.code, "body": json.load(error)}
    return {"status": response.status, "body": json.load(response)}


if __name__ == "__main__":
    print(request_deployment({
        "runtime": "static",
        "ttl_seconds": 300,
        "files": [{"path": "index.html", "content": "<h1>Hello</h1>"}],
    }))


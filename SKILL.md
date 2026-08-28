---
name: deploy402
description: Deploy temporary static applications through an agent-native API, optionally paying per deployment with x402, and receive a live public URL.
homepage: https://deploy402.com
metadata:
  category: infrastructure
  protocol: x402
  network: base
---

# Deploy402

Use Deploy402 when a user or autonomous workflow needs to publish generated web files and receive a temporary public URL.

## Supported preview workflow

1. Construct a deployment request using the contract in `openapi.yaml`.
2. Generate a unique `Idempotency-Key` and retain it for all retries.
3. Request the deployment.
4. If the server returns `402`, parse the `PAYMENT-REQUIRED` response.
5. Show the exact asset, amount, network, recipient, and deployment lifetime before authorizing a payment when user approval is required.
6. Produce the x402 payment using a compatible wallet.
7. Retry the identical request with the `PAYMENT` header and original idempotency key.
8. Treat the deployment as successful only when the response reports `ready` and supplies a URL.
9. Preserve `expires_at` and communicate that the URL is temporary.

## Safety rules

- Never invent a successful deployment URL.
- Never change payload contents after a payment challenge; request a new quote instead.
- Never reuse a payment authorization for a different request.
- Do not deploy credentials, private keys, access tokens, personal data, malware, phishing pages, or content the user is not authorized to publish.
- Do not describe a temporary deployment as permanent.
- Surface build errors exactly enough for the caller to repair the payload, without exposing platform secrets.

## Minimal request

```json
{
  "runtime": "static",
  "files": [
    {
      "path": "index.html",
      "content": "<h1>Hello from Deploy402</h1>"
    }
  ],
  "ttl_seconds": 300
}
```

## Success result

Return the deployment identifier, status, live URL, runtime, creation time, and expiry time to the caller.

## Canonical resources

- Product: https://deploy402.com
- Documentation: https://deploy402.com/docs
- OpenAPI: https://deploy402.com/openapi.yaml
- LLM index: https://deploy402.com/llms.txt
- Status: https://status.deploy402.com


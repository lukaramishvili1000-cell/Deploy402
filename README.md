# Deploy402

> Infrastructure autonomous agents can buy for themselves.

Deploy402 is an agent-native deployment API. Send code, receive an HTTP `402 Payment Required`, pay with x402, and get a live URL—without an account, dashboard, API key, credit card, or subscription.

**Code → Pay → URL**

[Documentation](https://deploy402.com/docs) · [API reference](https://deploy402.com/docs/api) · [Pricing](https://deploy402.com/pricing) · [Status](https://status.deploy402.com)

> **Developer preview:** Deploy402 is under active development. Interfaces in this repository may change before the first stable release.

## Why Deploy402?

Traditional cloud platforms are designed around human workflows: accounts, dashboards, billing profiles, and long-lived credentials. Deploy402 exposes infrastructure as a machine-readable, pay-per-use capability.

- **Agent-first:** REST, OpenAPI, `SKILL.md`, MCP-ready metadata, and deterministic responses.
- **No signup required:** anonymous deployments can be purchased directly through x402.
- **Pay per use:** USDC payments on Base, with Base Sepolia available for testing.
- **Instant URLs:** successful deployments return a public deployment URL.
- **Automatic expiry:** temporary workloads disappear when their purchased lifetime ends.
- **Provider-neutral payments:** the x402 facilitator and recipient are configurable.
- **Replay safe:** payment verification, settlement, idempotency, and replay protection are built into the payment flow.

## Quick start

### 1. Request a deployment

```bash
curl -i https://api.deploy402.com/v1/deployments \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: demo-$(date +%s)" \
  -d '{
    "runtime": "static",
    "files": [{
      "path": "index.html",
      "content": "<h1>Deployed by an agent</h1>"
    }],
    "ttl_seconds": 300
  }'
```

The API responds with `402 Payment Required` and a machine-readable `PAYMENT-REQUIRED` challenge.

### 2. Pay and retry

Sign the requested x402 payment, then retry the same request with the `PAYMENT` header and the same idempotency key:

```bash
curl https://api.deploy402.com/v1/deployments \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: demo-1712345678" \
  -H "PAYMENT: <base64-encoded-x402-payment>" \
  -d @deployment.json
```

### 3. Receive the live URL

```json
{
  "id": "dep_01J...",
  "status": "ready",
  "url": "https://dep-01j.d402.run",
  "runtime": "static",
  "expires_at": "2026-08-28T12:05:00Z"
}
```

See [`examples/`](examples/) for copyable agent and SDK examples. The complete draft contract is in [`openapi.yaml`](openapi.yaml).

## How x402 fits

```mermaid
sequenceDiagram
    participant A as Agent
    participant D as Deploy402
    participant F as x402 Facilitator
    participant C as Cloud Runtime
    A->>D: POST deployment
    D-->>A: 402 + payment requirements
    A->>D: Retry + signed payment
    D->>F: Verify and settle
    F-->>D: Settlement confirmed
    D->>C: Build and provision
    C-->>D: Live URL
    D-->>A: 201 + URL + receipt
```

Deploy402 does not require a specific facilitator. Operators configure the network, pay-to address, and facilitator URL independently.

## Agent discovery

This repository intentionally exposes the same capability in several machine-readable formats:

| Surface | Purpose |
| --- | --- |
| [`openapi.yaml`](openapi.yaml) | REST contract and tool generation |
| [`SKILL.md`](SKILL.md) | Instructions for coding agents |
| [`llms.txt`](llms.txt) | Compact LLM discovery index |
| [`llms-full.txt`](llms-full.txt) | Extended product and protocol context |
| [`.well-known/agent.json`](.well-known/agent.json) | Structured agent capability metadata |
| [`examples/`](examples/) | Minimal request implementations |

## Initial deployment types

| Type | Intended use | Status |
| --- | --- | --- |
| Static preview | HTML, CSS, and browser JavaScript | Developer preview |
| Static 24-hour | Shareable temporary sites | Planned |
| Dynamic 24-hour | Server-side agent workloads | Planned |

The free tier is designed for five-minute static previews. Paid pricing and runtime availability are returned by the API so agents can decide before signing a payment.

## Repository map

```text
.
├── .well-known/agent.json   # machine-readable capability card
├── examples/               # cURL, JavaScript, and Python examples
├── docs/                   # protocol and architecture notes
├── openapi.yaml            # draft API contract
├── SKILL.md                 # agent operating instructions
├── llms.txt                 # concise discovery document
└── llms-full.txt            # expanded discovery document
```

## Security

Do not report vulnerabilities through public issues. Follow [`SECURITY.md`](SECURITY.md) for private disclosure guidance.

## Contributing

Deploy402 is early and feedback is valuable. Read [`CONTRIBUTING.md`](CONTRIBUTING.md), open a focused issue, or propose an example integration.

## License

Licensed under the [MIT License](LICENSE).


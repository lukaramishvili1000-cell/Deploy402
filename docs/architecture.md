# Architecture

Deploy402 separates deployment orchestration from payment settlement so the x402 facilitator remains replaceable.

```mermaid
flowchart TD
    A[Agent or developer] --> B[Deploy402 API]
    B --> C[Validation and quote]
    C --> D[x402 verification]
    D --> E[Deployment orchestrator]
    E --> F[Cloudflare runtime]
    F --> G[Temporary live URL]
```

## Design principles

1. **Machine-readable by default.** Every important state is available through HTTP and structured data.
2. **Validate before payment.** Reject structurally invalid workloads before asking the caller to authorize funds.
3. **Provider neutrality.** Payment network, pay-to address, and facilitator URL are configuration boundaries.
4. **Idempotent retries.** A caller can safely retry after transport failures without purchasing duplicate deployments.
5. **Explicit lifetimes.** Every temporary deployment carries an authoritative expiry timestamp.
6. **No secrets in workloads.** Static previews are public and must never contain credentials.

## Domains

- `deploy402.com` — product, documentation, dashboard, discovery, and API entry points.
- `*.d402.run` — isolated customer deployment URLs.

The deployment domain is intentionally separate from the product domain to reduce trust and cookie-boundary risk.


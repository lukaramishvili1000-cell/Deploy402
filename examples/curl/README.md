# cURL example

Request a quote or free preview:

```bash
curl -i https://api.deploy402.com/v1/deployments \
  -H 'Content-Type: application/json' \
  -H 'Idempotency-Key: deploy402-curl-001' \
  --data-binary @../deployment.json
```

If payment is required, sign the returned x402 requirements with a compatible wallet and retry the identical request with `-H 'PAYMENT: <encoded-payment>'`.

Never put a private key in this repository, command history, or deployment payload.


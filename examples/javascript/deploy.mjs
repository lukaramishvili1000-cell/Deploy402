const API_URL = "https://api.deploy402.com/v1/deployments";

export async function requestDeployment(payload, options = {}) {
  const idempotencyKey = options.idempotencyKey ?? crypto.randomUUID();
  const headers = {
    "content-type": "application/json",
    "idempotency-key": idempotencyKey,
  };

  if (options.payment) headers.PAYMENT = options.payment;

  const response = await fetch(API_URL, {
    method: "POST",
    headers,
    body: JSON.stringify(payload),
  });

  const body = await response.json();
  return {
    status: response.status,
    idempotencyKey,
    paymentRequired: response.headers.get("PAYMENT-REQUIRED"),
    paymentResponse: response.headers.get("PAYMENT-RESPONSE"),
    body,
  };
}

const result = await requestDeployment({
  runtime: "static",
  ttl_seconds: 300,
  files: [{ path: "index.html", content: "<h1>Hello from an agent</h1>" }],
});

console.log(JSON.stringify(result, null, 2));


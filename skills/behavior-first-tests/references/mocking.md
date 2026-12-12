# When to mock

Mock at system boundaries only:

- External APIs (payment, email and the like).
- Databases, sometimes; prefer a test database.
- Time and randomness.
- The file system, sometimes.

Do not mock your own classes or modules, internal collaborators, or anything else you control.

## Design for mockability

1. Inject external dependencies instead of constructing them inside the function.

```typescript
// Easy to mock
function processPayment(order, paymentClient) {
  return paymentClient.charge(order.total);
}

// Hard to mock
function processPayment(order) {
  const client = new PaymentClient(process.env.PAYMENT_API_KEY);
  return client.charge(order.total);
}
```

2. Prefer SDK-style interfaces over generic fetchers: one specific function per external operation, not one generic function with conditional logic.

```typescript
// GOOD: each function is independently mockable
const api = {
  getUser: (id) => fetch(`/user/${id}`),
  getOrders: (userId) => fetch(`/user/${userId}/orders`),
  createOrder: (data) => fetch("/orders", { method: "POST", body: data }),
};

// BAD: the mock needs conditional logic to answer
const api = {
  fetch: (endpoint, options) => fetch(endpoint, options),
};
```

With the SDK shape each mock returns one specific shape, test setup has no branching, and it is obvious which endpoints a test exercises.

## Fakes of libraries you do not own

A hand-made fake of a third-party library encodes your guess about its interface, and every test built on it inherits the guess. In one case, a fake method took an ID where the real library's method takes an object. Every unit test stayed green while the application read `undefined` from the real call on every run.

When the code under test is glue around a library, test at the seam with the real library loaded: import its real module in the test, or run its real source in the test environment. Keep fakes for boundaries you cannot load (a remote service, the clock), and check each fake's signature against the library's own source or type definitions before trusting it.

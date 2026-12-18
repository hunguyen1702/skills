# Designing for doubles

Read this when the code under test builds its own dependency, or reaches a service through one generic call. Which dependencies get a double at all is decided in "Test doubles" in `SKILL.md`.

**Dependency injection**: Pass a dependency in, so a test can pass a double.
- Good:

  ```typescript
  function processPayment(order, paymentClient) {
    return paymentClient.charge(order.total);
  }
  ```

- Bad: the code builds the dependency itself, so a test cannot replace it.

  ```typescript
  function processPayment(order) {
    const client = new StripeClient(process.env.STRIPE_KEY);
    return client.charge(order.total);
  }
  ```

**One function per operation**: Give each external operation its own function, so each double returns one shape, the setup holds no conditional logic, and the test shows which operations it uses.
- Good:

  ```typescript
  const api = {
    getUser: (id) => fetch(`/users/${id}`),
    getOrders: (userId) => fetch(`/users/${userId}/orders`),
    createOrder: (data) => fetch('/orders', { method: 'POST', body: data }),
  };
  ```

- Bad: one generic fetcher, so the double needs conditional logic to answer each endpoint.

  ```typescript
  const api = {
    fetch: (endpoint, options) => fetch(endpoint, options),
  };
  ```

# Examples

Longer examples for the principles in "Good tests" in `SKILL.md`. They use TypeScript and Jest; the principles hold in every language.

**Interface**: Test through the public interface.
- Good: asserts what the caller gets back.

  ```typescript
  test("user can check out with a valid cart", async () => {
    const cart = createCart();
    cart.add(product);
    const result = await checkout(cart, paymentMethod);
    expect(result.status).toBe("confirmed");
  });
  ```

- Bad: asserts a call between internal parts.

  ```typescript
  test("checkout calls paymentService.process", async () => {
    const mockPayment = jest.mock(paymentService);
    await checkout(cart, payment);
    expect(mockPayment.process).toHaveBeenCalledWith(cart.total);
  });
  ```

**Interface, side channel**: Read results back through the interface, not around it.
- Good:

  ```typescript
  test("a created user can be retrieved", async () => {
    const user = await createUser({ name: "Alice" });
    const retrieved = await getUser(user.id);
    expect(retrieved.name).toBe("Alice");
  });
  ```

- Bad: queries the database directly.

  ```typescript
  test("createUser saves to the database", async () => {
    await createUser({ name: "Alice" });
    const row = await db.query("SELECT * FROM users WHERE name = ?", ["Alice"]);
    expect(row).toBeDefined();
  });
  ```

**Expected values**: Take the expected value from an independent source.
- Good:

  ```typescript
  test("calculateTotal sums the line items", () => {
    expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15);
  });
  ```

- Bad: recomputes the expected value the way the code does.

  ```typescript
  test("calculateTotal sums the line items", () => {
    const items = [{ price: 10 }, { price: 5 }];
    const expected = items.reduce((sum, i) => sum + i.price, 0);
    expect(calculateTotal(items)).toBe(expected);
  });
  ```

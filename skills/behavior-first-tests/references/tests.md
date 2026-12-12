# Good and bad tests

## Good tests

Integration style: test through real interfaces, not mocks of internal parts.

```typescript
// GOOD: tests observable behavior
test("user can check out with a valid cart", async () => {
  const cart = createCart();
  cart.add(product);
  const result = await checkout(cart, paymentMethod);
  expect(result.status).toBe("confirmed");
});
```

```python
# GOOD: the same shape in pytest; the expected value is a known literal
def test_user_can_check_out_with_valid_cart():
    cart = create_cart()
    cart.add(product)
    result = checkout(cart, payment_method)
    assert result.status == "confirmed"
```

Characteristics:

- Tests behavior that users or callers care about.
- Uses the public API only.
- Survives internal refactors.
- Describes what, not how.
- Makes one logical assertion per test.

## Bad tests

Implementation-detail tests are coupled to internal structure.

```typescript
// BAD: tests implementation details
test("checkout calls paymentService.process", async () => {
  const mockPayment = jest.mock(paymentService);
  await checkout(cart, payment);
  expect(mockPayment.process).toHaveBeenCalledWith(cart.total);
});
```

Red flags:

- Mocking internal collaborators.
- Testing private methods.
- Asserting on call counts or call order.
- The test breaks on a refactor without a behavior change.
- The test name describes how, not what.
- Verifying through external means instead of the interface.

```typescript
// BAD: bypasses the interface to verify
test("createUser saves to database", async () => {
  await createUser({ name: "Alice" });
  const row = await db.query("SELECT * FROM users WHERE name = ?", ["Alice"]);
  expect(row).toBeDefined();
});

// GOOD: verifies through the interface
test("createUser makes the user retrievable", async () => {
  const user = await createUser({ name: "Alice" });
  const retrieved = await getUser(user.id);
  expect(retrieved.name).toBe("Alice");
});
```

## Tautological tests

The expected value restates the implementation, so the test passes by construction.

```typescript
// BAD: the expected value is recomputed the way the code computes it
test("calculateTotal sums line items", () => {
  const items = [{ price: 10 }, { price: 5 }];
  const expected = items.reduce((sum, i) => sum + i.price, 0);
  expect(calculateTotal(items)).toBe(expected);
});

// GOOD: the expected value is an independent, known literal
test("calculateTotal sums line items", () => {
  expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15);
});
```

```python
# BAD: sum() is the implementation
def test_calculate_total():
    items = [Item(10), Item(5)]
    assert calculate_total(items) == sum(i.price for i in items)

# GOOD: a literal from a worked example
def test_calculate_total():
    assert calculate_total([Item(10), Item(5)]) == 15
```

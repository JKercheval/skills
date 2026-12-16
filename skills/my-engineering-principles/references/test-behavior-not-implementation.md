# Test behavior, not implementation

A test should call the code the way its users do and check the result they observe against a literal expected value.

**What incorrect behavior would this test catch?** For a preview command, check that it reports both expected paths and writes neither file. A normal run with the same input should write both. An assertion that every reported path looks right also passes on an empty list.

Look for assertions that miss the defect you care about.
- `is not None` catches a missing return value. It still accepts the wrong value. Similarly, truthiness, a nonempty result or the absence of an exception may leave the expected behavior unchecked.
- **Mock-only assertions:** only checking that a mock was or wasn't called.
- **Self-referential assertions:** the expected value comes from the code under test, like `assert f(x) == f(x)`.
- **Constant pins:** restating a constant, config default, or prompt string, like `assert MAX_RETRIES == 3`. These don't test behavior, and they break when someone legitimately changes the value.
- **Fixture checks:** asserting on data the test itself built, while the code under test never runs.

**The fix:** call the code with a concrete input and assert the literal output or the observable effect, like `assert slugify("Hello, World!") == "hello-world"`.
- For "nothing happens" cases, also assert that something does happen for a contrasting input in the same test.
- For a constant, test the behavior that uses it.
- For a mock, assert on what it received or the state after the call, not just that it was called.
- If you cannot identify a meaningful assertion, explain what the test leaves unverified.

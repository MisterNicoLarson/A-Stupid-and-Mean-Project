# Test

There are 3 kinds of tests in modern development:

- **Unit test**: this test is used to go through the whole function and check if we have any error. That means if we have a function named `division` which takes two numbers, we have to verify every way the function can fail and raise an error.
- **Integration test**: this test is used to check that several parts work well together. For example, we send a request to the API and we check that the route, the validation and the calculator give the right answer.
- **End to End**: this process is used to try the whole process, here we will check each function of the calculator in real time, like a real user would do.

The difference between a unit test and an integration test is the following: when you want to check if the car can start, you use an integration test. If the car doesn't start, you don't know which part caused it. But when you want to check if the wheel is turning or if the horn is honking, you use a unit test, which tests each component one by one.

# CI (Continuous Integration)

CI means that our tests are run automatically every time we push our code to GitHub.

1. We write the code and the tests.
2. We run `pytest` on our computer.
3. We do `git push`.
4. GitHub (with GitHub Actions) runs the same tests on a clean machine and tells us if everything passes ✅ or ❌.

The workflow files are in `.github/workflows/`. In our project:

- The `unit` job runs `pytest tests/unit`.
- The `integration` job runs `pytest tests/integration`, but only if the `unit` job passed.
- The dependencies are installed from `requirements.txt`.

Why it is useful: if something works on our computer but not on GitHub (a missing library, a file we forgot to commit), the CI shows it right away.

Be careful: the CI only runs the tests we wrote. If a bug has no test, the CI will stay green.
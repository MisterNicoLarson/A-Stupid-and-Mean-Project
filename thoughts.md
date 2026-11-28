# Test

There are 3 kinds of tests in modern development:

- **Unit test**: this test is used to go through the whole function and check if we have any error. That means if we have a function named `division` which takes two numbers, we have to verify every way the function can fail and raise an error.
- **Integration test**: this test is used to check that several parts work well together. For example, we send a request to the API and we check that the route, the validation and the calculator give the right answer.
- **End to End**: this process is used to try the whole process, here we will check each function of the calculator in real time, like a real user would do.

The difference between a unit test and an integration test is the following: when you want to check if the car can start, you use an integration test. If the car doesn't start, you don't know which part caused it. But when you want to check if the wheel is turning or if the horn is honking, you use a unit test, which tests each component one by one.
# Onsetto Challenge Submission: Henry Redder

## How to install:

1. Pull this project from Github onto your local machine
2. Install uv onto your local machine. See https://docs.astral.sh/uv/getting-started/installation/ for installation steps
3. Run the command: "uv sync" in your command line
4. Run the command: "uv run playwright install msedge" to automate the Edge browser (Pre-Installed for Windows)
5. Finally, use the command "uv run main.py" to run the main method

***If your computer doesn't have Microsoft Edge, the code can be easily switched to run on chrome or some other
browser in main.py. See: https://playwright.dev/python/docs/browsers for an explanation.

## How to run the two parts:

To run part 1 of this challenge, go to main.py and uncomment the challenge_part_1() function call in the main method, then run
"uv run main.py" from the command line. The same applies for part 2, but with the challenge_part_2() function call.

## Approaches & Tradeoffs:

For part 1, I decided to use Playwright for browser automation. This is because I have found it is dramatically easier to program automation
with than a tool like Selenium because of some of its auto-waiting features and its speed. Selenium is older and more widely used in the industry
so I do acknowledge that using Playwright extensively will result in finding errors that haven't been ironed out by a larger community. For this part, I broke the automation up into a sequence of independent steps and executed them in-order to successfully achieve the task.

For part 2, I decided to abstract the API client into its own class. This is sensible, since the end-user of the API should have to
know any internal details about authentication, or HTTP errors. They only need to know their email & password,
and can call any of the methods provided by the client to get any information they want. Additionally, maintaining a client class
assists with "maintaining state" when dealing with the expiration of any authentication token, and helps to prevent any unecessary tokens
from being passed around. One of the bigger downsides of creating an api client class rather than a set of procedural functions, is that it is
more of a hassle to set up mocks for testing. Although I did do testing on my own, I am very busy and have a limited time-frame to complete this challenge,
which is why I avoided extensive (and probably useless) unit testing.

Holistically, I used uv as a package manager and used git hooks to run linting with ruff pre-commit. This helps to stop the propagation of pesky bugs,
but of course, adds extra complexity to the development process.

Thanks for reading my README!
Best,
    Henry Redder

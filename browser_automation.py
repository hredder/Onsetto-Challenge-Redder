from playwright.sync_api import sync_playwright, Page


#Automate the sign-in process to the challenge site 
def auto_log_in(page: Page, email: str, password: str, mfa_code: str):

    #Go to login page
    page.goto("https://challenge.onsetto.dev")

    # Locate and interact with elements using built-in actions
    page.get_by_label("Username").fill(email)
    page.get_by_label("Password").fill(password)
    page.get_by_label("MFA").fill(mfa_code)
    
    # Click the sign-in button
    page.get_by_role("button", name="Sign in").click()

def fill_banking_details(page: Page, routing_num: str, account_num: str):

    #Go to /app/account and submit banking details, payment method
    page.goto("https://challenge.onsetto.dev/app/account")

    # Locate and interact with elements using built-in actions
    page.get_by_label("Username").fill(email)
    page.get_by_label("Password").fill(password)
    page.get_by_label("MFA").fill(mfa_code)

def fill_payment_method(page: Page, name: str, expire_month: int, expire_year: int, cvc: str):

    #Go to /app/account and submit banking details, payment method
    page.goto("https://challenge.onsetto.dev/app/account")

    # Locate and interact with elements using built-in actions
    page.get_by_label("Username").fill(email)
    page.get_by_label("Password").fill(password)
    page.get_by_label("MFA").fill(mfa_code)

def verify_saved_data(page: Page) -> bool:
    #Go to last updated summary and verify the saved data
    page.goto("https://challenge.onsetto.dev/app/summary")



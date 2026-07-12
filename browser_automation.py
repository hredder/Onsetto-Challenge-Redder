from playwright.sync_api import sync_playwright, Page


#Automate the sign-in process to the challenge site 
def auto_log_in(page: Page, email: str, password: str, mfa_code: str):

    #Go to login page
    page.goto("https://challenge.onsetto.dev/login")
    
    # Fill the email & password
    page.get_by_label("email").fill(email)
    page.get_by_label("password").fill(password)

    # Click the sign-in button
    page.get_by_role("button", name="Sign in").click()

    #Enter the MFA Code
    page.locator("[data-input-otp-container=\"true\"] input").fill(mfa_code)
    
    # Click the Verify button
    page.get_by_role("button", name="Verify").click()


def fill_banking_details(page: Page, routing_num: str, account_num: str):

    #Go to /app/account and submit banking details, payment method
    page.goto("https://challenge.onsetto.dev/app/account")

    # Enter bank info into page
    page.locator("#bank-routing").fill(routing_num)
    page.locator("#bank-account").fill(account_num)

    #Save the banking details
    page.locator("#bank-save").click()
   

def fill_payment_method(page: Page, card_holder: str, card_number: str, expire_month: int, expire_year: int, cvc: str):

    #Go to /app/account and submit banking details, payment method
    page.goto("https://challenge.onsetto.dev/app/account")

    # Enter payment info into page
    page.locator("#card-holder").fill(card_holder)
    page.locator("#card-number").fill(card_number)
    page.locator("#card-exp-month").fill(str(expire_month))
    page.locator("#card-exp-year").fill(str(expire_year))
    page.locator("#card-cvc").fill(str(cvc))
    
    #Save card details
    page.locator("#card-save").click()


def verify_saved_data(page: Page, routing_num: str, account_num: str, card_num: str, exp_month: int, exp_year: int) -> bool:
    
    #Go to /app/account and submit banking details, payment method
    page.goto("https://challenge.onsetto.dev/app/account")

    banking_saved_info = page.locator("[data-testid=\"bank-saved-info\"] p:first-child").inner_html()
    payment_saved_info = page.locator("[data-testid=\"payment-saved-info\"] p:first-child").inner_html()

    routing_num = banking_saved_info.split(' ')[1]
    account_num = banking_saved_info.split(' ')[-1]

    card_num_last4 = payment_saved_info.split(' ')[3]
    ending_date = payment_saved_info.split(' ')[-1]

    print(routing_num)
    print(account_num)
    print(card_num_last4)
    print(ending_date)

    return True




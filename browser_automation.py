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
    
    page.pause()
    #Save card details
    page.locator("#card-save").click()

    page.pause()


def verify_saved_data(page: Page, routing_num: str, account_num: str, card_num: str, exp_month: int, exp_year: int) -> bool:
    
    #Go to /app/account and submit banking details, payment method
    page.goto("https://challenge.onsetto.dev/app/account")

    page.pause()

    banking_saved_info = page.locator("[data-testid=\"bank-saved-info\"] p:first-child").inner_html()
    payment_saved_info = page.locator("[data-testid=\"payment-saved-info\"] p:first-child").inner_html()

    masked_routing_num = banking_saved_info.split(' ')[1]
    masked_account_num = banking_saved_info.split(' ')[-1]

    card_num_last4 = payment_saved_info.split(' ')[3]
    exp_date = payment_saved_info.split(' ')[-1]

    #Check last 4 digits of card number
    if card_num[-4:] != card_num_last4:
        print(card_num_last4)
        print(card_num[-4:])
        print("Error Verifying Card Number")
        return False
    
    #Check structure of routing number
    if len(routing_num) != len(masked_routing_num) or masked_routing_num[-4:] != routing_num[-4:]:
        print("Error Verifying Routing Number")
        return False
    
    #Check structure of account number
    if len(account_num) != len(masked_account_num) or masked_account_num[-4:] != account_num[-4:]:
        print("Error Verifying Account Number")
        return False
        
    #Check month
    if int(exp_date.split('/')[0]) != exp_month:
        print("Error Verifying Expiration Month")
        return False
    
    #Check year
    if int(exp_date.split('/')[1]) != exp_year:
        print("Error Verifying Expiration Year")
        return False

    return True




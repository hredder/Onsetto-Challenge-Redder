# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "playwright>=1.61.0",
#     "requests>=2.34.2",
# ]
# ///

import browser_automation as bau
from api_client import APIClient 
from playwright.sync_api import sync_playwright

#Part 1: Browser Automation
def challenge_part_1():
    with sync_playwright() as p:
        #Create browser and new page
        browser = p.chromium.launch(channel="msedge", headless=False)
        page = browser.new_page()

        #Fill-in the login information
        bau.auto_log_in(page, email=email, password=pswd, mfa_code=mfa_code)

        
        #Fill banking details and payment method
        bau.fill_banking_details(page, routing_num=routing_num, account_num=account_num)
        bau.fill_payment_method(page, card_holder=cardholder_name, card_number=card_number, expire_month=exp_month,
                                expire_year=exp_year, cvc=cvc)

        
        #Verify data
        if bau.verify_saved_data(page, routing_num=routing_num, account_num=account_num, card_num=card_number, exp_month=exp_month, exp_year=exp_year):
             print("Successfully verified data shows in \"Last Updated\" summary!")
        else:
             print("Failed to save data.")

        
        #Tear-Down the browser
        browser.close()

#Part 2: Python API Client
def challenge_part_2():
        
        #Create the Client (This will log-in the user)
        client = APIClient(email=email, password=pswd)

        #Update the banking details
        banking_info = client.update_banking(routing_number=routing_num, account_number=account_num)

        if banking_info:
             rt_masked = banking_info["routing_masked"]
             ac_masked = banking_info["account_masked"]
             print(f"Your Routing Number (Masked): {rt_masked}")
             print(f"Your Account Number (Masked): {ac_masked}")

        #Update the payment method
        payment_info = client.update_payment(cardholder_name=cardholder_name, card_number=card_number, 
                              exp_month=exp_month, exp_year=exp_year, cvc=cvc)
        
        if payment_info:
            masked_prefix = "•" * (len(card_number) - 4)
            last_four = payment_info["last4"]
            print(f"Your Card Number (Masked): {masked_prefix}{last_four}")

#Run this main method to see the results of the challenge
if __name__ == "__main__":

    #LOGIN DETAILS 
    # (Secure info like this shouldn't really hardcoded this way. 
    # However, we are using fake data. Additionally, hardcoding will make make it signicantly less annoying for you to run & test the code.
    # Thus, it remains hard-coded. )
    email = "candidate1@onsetto.test"
    pswd = "Password123!"
    mfa_code = "1234"

    #BANKING DETAILS
    routing_num = "021000031"
    account_num = "1234567890"

    #PAYMENT DETAILS
    cardholder_name = "Test User"
    card_number = "4242424242424242"
    exp_year = 2027
    exp_month = 12
    cvc = "123"

    print("Running Henry Redder's Onsetto Challenge Submission")
    #Uncomment below to run the first part
    #challenge_part_1()

    #Uncomment below to run the second part
    #challenge_part_2()

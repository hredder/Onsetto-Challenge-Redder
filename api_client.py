# /// script
# requires-python = ">=3.14"
# dependencies = [
#     "requests>=2.34.2",
# ]
# ///
import requests
import time

class APIClient:

    ############# PRIVATE METHODS #####################

    #Initialize the Onsetto Client
    def __init__(self, email: str, password: str):

        #Set generic client details
        self.base_url = "https://zvyhufnwclhcvmgtqxwp.supabase.co/functions/v1/api-v1"
        self.mfa_code = 1234
        self.timeout_limit = 7

        #Get the mfa token and verify with the server to get bearer token
        mfa_token = self._get_mfa_token(email, password)
        self._verify(mfa_token, self.mfa_code)


    #Get an authentication token for the client. Additionally, get refresh token & set client's token expiration time
    #POST: /auth/token
    def _get_mfa_token(self, email: str, password: str):
        
        #Create data & headers -> Send the response
        req_data = {"email": email,"password": password}
        req_headers = {'Content-Type': 'application/json'}

        try:
            response = requests.post(f"{self.base_url}/auth/token", json=req_data, headers=req_headers)
        except requests.exceptions.Timeout:
            print("Error: The request timed out")
            return None

        #Handle response errors and return mfa token
        json_auth_token = self._handle_response(response)

        if json_auth_token and json_auth_token['mfa_required']:
            return json_auth_token['mfa_token']
    
    #POST: /auth/mfa/verify
    def _verify(self, mfa_token: str, mfa_code: str):

        #Create data & headers -> Send the response
        req_data = {"mfa_token": mfa_token,"code": mfa_code}
        req_headers = {'Content-Type': 'application/json'}

        try:
            response = requests.post(f"{self.base_url}/auth/mfa/verify", json=req_data, headers=req_headers)
        except requests.exceptions.Timeout:
            print("Error: The request timed out")
            return None
        
        #Handle response errors and return access token
        json_access_token = self._handle_response(response)

        if json_access_token:
            self.bearer_token = json_access_token['access_token']
            self.refresh_token = json_access_token['refresh_token']
            self.exp_time = time.time() + json_access_token['expires_in']

    #Handle a response from the server and return JSON data
    def _handle_response(self, response: requests.Response):
        try:
            response.raise_for_status() #Raise error for 4XX/5XX errors
        except requests.exceptions.HTTPError as e:
            if response.status_code == 401:
                print(f"Authentication Failed Error: {e}")
                return None
            
            #Permission Error (MFA)
            elif response.status_code == 403:
                print(f"Permission Error: MFA invalid: {e}")
                return None
                
            #Validation Error
            elif response.status_code == 400:
                print(f"Validation Error: {e}")
                return None
            
            #Validation / Semantic Error
            elif response.status_code == 422:
                print(f"Unprocessable Entity Error: {e}")
                return None
            
            #Rate Limit Error
            elif response.status_code == 429:
                print(f"Rate Limited Error: {e}")
                return None
            
        except requests.exceptions.RequestException as e:
            print ("Request failed:", e)
            return None
        return response.json()
    
    #Refresh the OAuth token if we have passed the expiration time
    def _refresh_auth_token(self):

        #Give 10 second buffer to avoid issues with network delay issues when sending a request
        if time.time() > self.exp_time - 10:
            self._verify(self.refresh_token, self.mfa_code)

    ############# PUBLIC METHODS #####################

    #GET: /me
    def get_me(self):
        #Check if auth token needs to be refreshed
        self._refresh_auth_token()

        #Create header -> Send the response
        req_headers = {'Authorization': f"Bearer {self.bearer_token}"}

        try:
            response = requests.get(f"{self.base_url}/me", headers=req_headers)
        except requests.exceptions.Timeout:
            print("Error: The request timed out")
            return None

        return self._handle_response(response)
    
    #GET: /listings
    def get_listings(self):

        #Check if auth token needs to be refreshed
        self._refresh_auth_token()

        #Create header -> Send the response
        req_headers = {'Authorization': f"Bearer {self.bearer_token}"}

        try:
            response = requests.get(f"{self.base_url}/listings", headers=req_headers)
        except requests.exceptions.Timeout:
            print("Error: The request timed out")
            return None
        
        return self._handle_response(response)

    #GET: /orders
    def get_orders(self):

        #Check if auth token needs to be refreshed
        self._refresh_auth_token()

        #Create header -> Send the response
        req_headers = {'Authorization': f"Bearer {self.bearer_token}"}

        try:
            response = requests.get(f"{self.base_url}/orders", headers=req_headers)
        except requests.exceptions.Timeout:
            print("Error: The request timed out")
            return None
        
        return self._handle_response(response)

    #POST: /orders
    def create_order(self, uuid: str):

        #Check if auth token needs to be refreshed
        self._refresh_auth_token()

        #Create data & headers -> Send the response
        req_data = {"listing_id": uuid}
        req_headers = {'Authorization': f"Bearer {self.bearer_token}", 'Content-Type': 'application/json'}

        try:
            response = requests.post(f"{self.base_url}/orders", json=req_data, headers=req_headers)
        except requests.exceptions.Timeout:
            print("Error: The request timed out")
            return None

        return self._handle_response(response)
    
    #PUT: /account/banking
    def update_banking(self, routing_number: str, account_number: str):

        #Check if auth token needs to be refreshed
        self._refresh_auth_token()

        #Create data & headers -> Send the response
        req_data = {"routing_number": routing_number, "account_number": account_number}
        req_headers = {'Authorization': f"Bearer {self.bearer_token}", 'Content-Type': 'application/json'}

        try:
            response = requests.put(f"{self.base_url}/account/banking", json=req_data, headers=req_headers)
        except requests.exceptions.Timeout:
            print("Error: The request timed out")
            return None

        return self._handle_response(response)
    
    #PUT: /account/payment
    def update_payment(self, cardholder_name: str, card_number: str, exp_month: int, exp_year: int, cvc: str):

        #Check if auth token needs to be refreshed
        self._refresh_auth_token()

        #Create data & headers -> Send the response
        req_data = { 
                        "cardholder_name": cardholder_name, 
                        "card_number": card_number,
                        "exp_month": exp_month,
                        "exp_year": exp_year,
                        "cvc": cvc
        }
        req_headers = {'Authorization': f"Bearer {self.bearer_token}", 'Content-Type': 'application/json'}
        try:
            response = requests.put(f"{self.base_url}/account/payment", json=req_data, headers=req_headers)
        except requests.exceptions.Timeout:
            print("Error: The request timed out")
            return None
        return self._handle_response(response)


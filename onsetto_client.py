import requests
import base64

class OnsettoClient:

    ############# PRIVATE METHODS #####################

    #Initialize the Onsetto Client
    def __init__(self, email: str, password: str):

        #Set the base url
        self.base_url = "https://zvyhufnwclhcvmgtqxwp.supabase.co/functions/v1/api-v1"
        self.verification_code = 1234

        #Get the mfa token and verify with the server to get bearer token
        mfa_token = self._get_mfa_token(email, password)
        self.bearer_token = self._verify(mfa_token, self.verification_code)
        print(self.bearer_token)

    #Get an authentication token for the client
    #POST: /auth/token
    def _get_mfa_token(self, email: str, password: str):

        #Create data & headers -> Send the response
        req_data = {"email": email,"password": password}
        req_headers = {'Content-Type': 'application/json'}
        response = requests.post(f"{self.base_url}/auth/token", json=req_data, headers=req_headers)

        #Handle response errors and return mfa token
        json_auth_token = self._handle_response(response)

        if json_auth_token and json_auth_token['mfa_required']:
            return json_auth_token["mfa_token"]
    
    #POST: /auth/mfa/verify
    def _verify(self, mfa_token, mfa_code):

        #Create data & headers -> Send the response
        req_data = {"mfa_token": mfa_token,"code": mfa_code}
        req_headers = {'Content-Type': 'application/json'}
        response = requests.post(f"{self.base_url}/auth/mfa/verify", json=req_data, headers=req_headers)

        #Handle response errors and return access token
        json_access_token = self._handle_response(response)

        if json_access_token:
            return json_access_token["access_token"]

    #Handle a response from the server and return JSON data
    def _handle_response(self, response: requests.Response):
        try:
            response.raise_for_status() #Raise error for 4XX/5XX errors
        except requests.exceptions.Timeout:
            print("Request timed out")
            return None
        except requests.exceptions.RequestException as e:
            print ("Request failed:", e)
            return None
        return response.json()

    ############# PRIVATE METHODS #####################

    #GET: /me
    def get_me(self):
        #Create header -> Send the response
        req_headers = {'Authorization': f"Bearer {self.bearer_token}"}
        response = requests.get(f"{self.base_url}/me", headers=req_headers)
        return self._handle_response(response)
    
    #GET: /listings
    def get_listings(self):
        #Create header -> Send the response
        req_headers = {'Authorization': f"Bearer {self.bearer_token}"}
        response = requests.get(f"{self.base_url}/listings", headers=req_headers)
        return self._handle_response(response)

    #GET: /orders
    def get_orders(self):
        #Create header -> Send the response
        req_headers = {'Authorization': f"Bearer {self.bearer_token}"}
        response = requests.get(f"{self.base_url}/orders", headers=req_headers)
        return self._handle_response(response)

    #POST: /orders
    def create_order(self, uuid: str):
        #Create data & headers -> Send the response
        req_data = {"listing_id": uuid}
        req_headers = {'Authorization': f"Bearer {self.bearer_token}", 'Content-Type': 'application/json'}
        response = requests.post(f"{self.base_url}/orders", json=req_data, headers=req_headers)
        return self._handle_response(response)
    
    #PUT: /account/banking
    def update_banking(self, routing_number: str, account_number: str):
        #Create data & headers -> Send the response
        req_data = {"routing_number": routing_number, "account_number": account_number}
        req_headers = {'Authorization': f"Bearer {self.bearer_token}", 'Content-Type': 'application/json'}
        response = requests.put(f"{self.base_url}/account/banking", json=req_data, headers=req_headers)
        return self._handle_response(response)
    
    #PUT: /account/payment
    def update_payment(self, cardholder_name: str, card_number: str, exp_month: int, exp_year: int, cvc: str):
        #Create data & headers -> Send the response
        req_data = { 
                        "cardholder_name": cardholder_name, 
                        "card_number": card_number,
                        "exp_month": exp_month,
                        "exp_year": exp_year,
                        "cvc": cvc
        }
        req_headers = {'Authorization': f"Bearer {self.bearer_token}", 'Content-Type': 'application/json'}
        response = requests.put(f"{self.base_url}/account/payment", json=req_data, headers=req_headers)
        return self._handle_response(response)


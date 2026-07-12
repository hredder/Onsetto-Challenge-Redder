import pytest
import onsetto_client
from unittest.mock import Mock, patch, MagicMock
from onsetto_client import OnsettoClient  # Adjust import based on your file structure


class TestOnsettoClient:
    """Test suite for OnsettoClient"""
    
    @pytest.fixture
    def mock_successful_response(self):
        """Fixture for a successful API response"""
        mock_response = Mock(spec=onsetto_client.Response)
        mock_response.status_code = 200
        mock_response.json.return_value = {"mfa_token": "test_mfa_token"}
        mock_response.raise_for_status.return_value = None
        return mock_response
    
    @pytest.fixture
    def mock_verify_response(self):
        """Fixture for successful verification response"""
        mock_response = Mock(spec=onsetto_client.Response)
        mock_response.status_code = 200
        mock_response.json.return_value = {"access_token": "test_bearer_token"}
        mock_response.raise_for_status.return_value = None
        return mock_response
    
    @pytest.fixture
    def mock_data_response(self):
        """Fixture for successful data response"""
        mock_response = Mock(spec=onsetto_client.Response)
        mock_response.status_code = 200
        mock_response.json.return_value = {"data": "test_data"}
        mock_response.raise_for_status.return_value = None
        return mock_response
    
    @pytest.fixture
    def mock_error_response(self):
        """Fixture for error API response"""
        mock_response = Mock(spec=onsetto_client.Response)
        mock_response.status_code = 400
        mock_response.raise_for_status.side_effect = onsetto_client.exceptions.HTTPError("Bad Request")
        return mock_response
    
    @pytest.fixture
    def mock_timeout_response(self):
        """Fixture for timeout response"""
        mock_response = Mock(spec=onsetto_client.Response)
        mock_response.raise_for_status.side_effect = onsetto_client.exceptions.Timeout("Request timed out")
        return mock_response
    
    @pytest.fixture
    def mock_request_exception(self):
        """Fixture for request exception"""
        mock_response = Mock(spec=onsetto_client.Response)
        mock_response.raise_for_status.side_effect = onsetto_client.exceptions.RequestException("Request failed")
        return mock_response

    # __init__ Tests
    @patch('requests.post')
    def test_init_success(self, mock_post, mock_successful_response, mock_verify_response):
        """Test successful initialization of OnsettoClient"""
        # Setup mocks
        mock_post.side_effect = [mock_successful_response, mock_verify_response]
        
        # Initialize client
        client = OnsettoClient("test@email.com", "test_password")
        
        # Assertions
        assert client.base_url == "https://zvyhufnwclhcvmgtqxwp.supabase.co/functions/v1/api-v1"
        assert client.verification_code == 1234
        assert client.bearer_token == "test_bearer_token"
        assert mock_post.call_count == 2
        
        # Verify first call (auth/token)
        first_call_args = mock_post.call_args_list[0]
        assert first_call_args[0][0] == f"{client.base_url}/auth/token"
        assert first_call_args[1]['json'] == {"email": "test@email.com", "password": "test_password"}
        
        # Verify second call (verify)
        second_call_args = mock_post.call_args_list[1]
        assert second_call_args[0][0] == f"{client.base_url}/verify"
        assert second_call_args[1]['json'] == {"mfa_token": "test_mfa_token", "code": 1234}

    @patch('requests.post')
    def test_init_auth_failure(self, mock_post, mock_error_response):
        """Test initialization with authentication failure"""
        mock_post.return_value = mock_error_response
        
        # Client should still initialize but have None bearer_token
        client = OnsettoClient("test@email.com", "test_password")
        
        assert client.bearer_token is None

    # _get_mfa_token Tests
    @patch('requests.post')
    def test_get_mfa_token_success(self, mock_post, mock_successful_response):
        """Test successful MFA token retrieval"""
        mock_post.return_value = mock_successful_response
        
        client = OnsettoClient("test@email.com", "test_password")
        # Override bearer_token to avoid verify call
        client.bearer_token = "test_token"
        
        result = client._get_mfa_token("test@email.com", "test_password")
        
        assert result == "test_mfa_token"
        mock_post.assert_called_once()
        assert mock_post.call_args[1]['json'] == {"email": "test@email.com", "password": "test_password"}

    # _verify Tests
    @patch('requests.post')
    def test_verify_success(self, mock_post, mock_verify_response):
        """Test successful MFA verification"""
        mock_post.return_value = mock_verify_response
        
        client = OnsettoClient("test@email.com", "test_password")
        result = client._verify("test_mfa_token", "1234")
        
        assert result == "test_bearer_token"
        mock_post.assert_called_once_with(
            f"{client.base_url}/verify",
            json={"mfa_token": "test_mfa_token", "code": "1234"},
            headers={'Content-type': 'application/json'}
        )

    # _handle_response Tests
    def test_handle_response_success(self, mock_successful_response):
        """Test successful response handling"""
        client = OnsettoClient("test@email.com", "test_password")
        result = client._handle_response(mock_successful_response)
        
        assert result == {"mfa_token": "test_mfa_token"}
        mock_successful_response.raise_for_status.assert_called_once()

    def test_handle_response_http_error(self, mock_error_response, capsys):
        """Test HTTP error response handling"""
        client = OnsettoClient("test@email.com", "test_password")
        result = client._handle_response(mock_error_response)
        
        # Should return None for error
        assert result is None
        
        # Check printed error
        captured = capsys.readouterr()
        assert "Request failed" in captured.out

    def test_handle_response_timeout(self, mock_timeout_response, capsys):
        """Test timeout response handling"""
        client = OnsettoClient("test@email.com", "test_password")
        result = client._handle_response(mock_timeout_response)
        
        assert result is None
        captured = capsys.readouterr()
        assert "Request timed out" in captured.out

    def test_handle_response_request_exception(self, mock_request_exception, capsys):
        """Test general request exception handling"""
        client = OnsettoClient("test@email.com", "test_password")
        result = client._handle_response(mock_request_exception)
        
        assert result is None
        captured = capsys.readouterr()
        assert "Request failed" in captured.out

    # GET /me Tests
    @patch('requests.get')
    def test_get_me_success(self, mock_get, mock_data_response):
        """Test successful GET /me request"""
        mock_get.return_value = mock_data_response
        
        client = OnsettoClient("test@email.com", "test_password")
        client.bearer_token = "test_bearer_token"  # Skip auth
        
        result = client.get_me()
        
        assert result == {"data": "test_data"}
        mock_get.assert_called_once_with(
            f"{client.base_url}/me",
            headers={'Authorization: Bearer': 'test_bearer_token'}
        )

    # GET /listings Tests
    @patch('requests.get')
    def test_get_listings_success(self, mock_get, mock_data_response):
        """Test successful GET /listings request"""
        mock_get.return_value = mock_data_response
        
        client = OnsettoClient("test@email.com", "test_password")
        client.bearer_token = "test_bearer_token"
        
        result = client.get_listings()
        
        assert result == {"data": "test_data"}
        mock_get.assert_called_once_with(
            f"{client.base_url}/listings",
            headers={'Authorization: Bearer': 'test_bearer_token'}
        )

    # GET /orders Tests
    @patch('requests.get')
    def test_get_orders_success(self, mock_get, mock_data_response):
        """Test successful GET /orders request"""
        mock_get.return_value = mock_data_response
        
        client = OnsettoClient("test@email.com", "test_password")
        client.bearer_token = "test_bearer_token"
        
        result = client.get_orders()
        
        assert result == {"data": "test_data"}
        mock_get.assert_called_once_with(
            f"{client.base_url}/orders",
            headers={'Authorization: Bearer': 'test_bearer_token'}
        )

    # POST /orders Tests
    @patch('requests.post')
    def test_create_order_success(self, mock_post, mock_data_response):
        """Test successful POST /orders request"""
        mock_post.return_value = mock_data_response
        
        client = OnsettoClient("test@email.com", "test_password")
        client.bearer_token = "test_bearer_token"
        
        result = client.create_order("test-uuid-123")
        
        assert result == {"data": "test_data"}
        mock_post.assert_called_once_with(
            f"{client.base_url}/orders",
            json={"listing_id": "test-uuid-123"},
            headers={'Authorization: Bearer': 'test_bearer_token', 'Content-type': 'application/json'}
        )

    # PUT /account/banking Tests
    @patch('requests.put')
    def test_update_banking_success(self, mock_put, mock_data_response):
        """Test successful PUT /account/banking request"""
        mock_put.return_value = mock_data_response
        
        client = OnsettoClient("test@email.com", "test_password")
        client.bearer_token = "test_bearer_token"
        
        result = client.update_banking("123456789", "987654321")
        
        assert result == {"data": "test_data"}
        mock_put.assert_called_once_with(
            f"{client.base_url}/account/banking",
            json={"routing_number": "123456789", "account_number": "987654321"},
            headers={'Authorization: Bearer': 'test_bearer_token', 'Content-type': 'application/json'}
        )

    # PUT /account/payment Tests
    @patch('requests.put')
    def test_update_payment_success(self, mock_put, mock_data_response):
        """Test successful PUT /account/payment request"""
        mock_put.return_value = mock_data_response
        
        client = OnsettoClient("test@email.com", "test_password")
        client.bearer_token = "test_bearer_token"
        
        result = client.update_payment(
            cardholder_name="John Doe",
            card_number="4111111111111111",
            exp_month=12,
            exp_year=2025,
            cvc="123"
        )
        
        expected_payload = {
            "cardholder_name": "John Doe",
            "card_number": "4111111111111111",
            "exp_month": 12,
            "exp_year": 2025,
            "cvc": "123"
        }
        
        assert result == {"data": "test_data"}
        mock_put.assert_called_once_with(
            f"{client.base_url}/account/payment",
            json=expected_payload,
            headers={'Authorization: Bearer': 'test_bearer_token', 'Content-type': 'application/json'}
        )

    # Error handling tests for all methods
    @patch('requests.get')
    def test_get_me_with_error(self, mock_get, mock_error_response, capsys):
        """Test GET /me with error response"""
        mock_get.return_value = mock_error_response
        
        client = OnsettoClient("test@email.com", "test_password")
        client.bearer_token = "test_bearer_token"
        
        result = client.get_me()
        
        assert result is None
        captured = capsys.readouterr()
        assert "Request failed" in captured.out

    @patch('requests.post')
    def test_create_order_with_timeout(self, mock_post, mock_timeout_response, capsys):
        """Test POST /orders with timeout"""
        mock_post.return_value = mock_timeout_response
        
        client = OnsettoClient("test@email.com", "test_password")
        client.bearer_token = "test_bearer_token"
        
        result = client.create_order("test-uuid")
        
        assert result is None
        captured = capsys.readouterr()
        assert "Request timed out" in captured.out

    # Parametrized tests for multiple scenarios
    @pytest.mark.parametrize("method_name,args,kwargs", [
        ("get_me", [], {}),
        ("get_listings", [], {}),
        ("get_orders", [], {}),
        ("create_order", ["test-uuid"], {}),
        ("update_banking", ["123456789", "987654321"], {}),
        ("update_payment", ["John Doe", "4111111111111111", 12, 2025, "123"], {}),
    ])
    @patch('requests.post')
    @patch('requests.get')
    @patch('requests.put')
    def test_all_methods_require_auth(self, mock_put, mock_get, mock_post, method_name, args, kwargs):
        """Test that all methods properly handle authentication"""
        # Setup mock for the specific method
        mock_response = Mock(spec=onsetto_client.Response)
        mock_response.status_code = 401
        mock_response.raise_for_status.side_effect = onsetto_client.exceptions.HTTPError("Unauthorized")
        
        # Assign appropriate mock based on method
        if method_name in ["get_me", "get_listings", "get_orders"]:
            mock_get.return_value = mock_response
        elif method_name in ["create_order"]:
            mock_post.return_value = mock_response
        elif method_name in ["update_banking", "update_payment"]:
            mock_put.return_value = mock_response
        
        client = OnsettoClient("test@email.com", "test_password")
        client.bearer_token = "test_bearer_token"
        
        # Call the method
        method = getattr(client, method_name)
        result = method(*args, **kwargs)
        
        # Should handle error and return None
        assert result is None
import pytest
import requests

# ==================== GLOBAL CONFIGURATION ====================
BASE_URL = "https://ocapicep-internal-qa.netgear.com/api/v2"

COMMON_HEADERS = {
    "Content-Type": "application/json"
}

# ==================== TEST FUNCTIONS ====================
def test_tc001_successful_user_registration_with_required_and_optional_fields():
    """
    Test ID: TC001
    Name: Successful User Registration with Required and Optional Fields
    Expected Behavior: A new user is successfully created, and the API returns a 200 status with a token and user ID.
    """
    url = BASE_URL + "/ocRegister_MFA"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "firstName": "fnamedemo",
      "lastName": "lnamedemo",
      "email": "newuser_positive@yopmail.com",
      "password": "Password@123",
      "country": "IN",
      "language": "en",
      "receiveCommunications": "0",
      "mailProgram": "1"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    response_data = response.json()
    assert response_data['meta']['code'] == 200
    assert 'token' in response_data['data'] and isinstance(response_data['data']['token'], str)
    assert 'userId' in response_data['data'] and isinstance(response_data['data']['userId'], str)
    assert response_data['data']['authCompleted'] is True

def test_tc002_attempt_to_register_an_existing_user():
    """
    Test ID: TC002
    Name: Attempt to Register an Existing User
    Expected Behavior: The API should return an error indicating the account already exists.
    """
    url = BASE_URL + "/ocRegister_MFA"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "firstName": "Existing",
      "lastName": "User",
      "email": "existinguser@yopmail.com",
      "password": "Password@123",
      "country": "US"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9013,
        "message": "Account already exists"
      }
    }
    assert response.json() == expected_response

def test_tc003_registration_with_missing_required_field_email():
    """
    Test ID: TC003
    Name: Registration with Missing Required Field (email)
    Expected Behavior: The API should return a resource validation error due to the missing email field.
    """
    url = BASE_URL + "/ocRegister_MFA"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "firstName": "Test",
      "lastName": "User",
      "password": "Password@123",
      "country": "CA"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9001,
        "message": "Resource validation error"
      }
    }
    assert response.json() == expected_response

def test_tc004_registration_with_invalid_email_format():
    """
    Test ID: TC004
    Name: Registration with Invalid Email Format
    Expected Behavior: The API should return a validation error specifying the email format is incorrect.
    """
    url = BASE_URL + "/ocRegister_MFA"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "firstName": "Test",
      "lastName": "User",
      "email": "invalid-email",
      "password": "Password@123",
      "country": "DE"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9001,
        "message": "Resource validation error",
        "validationErrors": {
          "_type": "_Collection",
          "items": [
            {
              "propertyPath": "email",
              "message": "Email must be between 6-190 symbols in public email format"
            }
          ]
        }
      }
    }
    assert response.json() == expected_response

def test_tc005_registration_with_a_weak_password():
    """
    Test ID: TC005
    Name: Registration with a Weak Password
    Expected Behavior: The API should return a validation error due to the password not meeting complexity requirements.
    """
    url = BASE_URL + "/ocRegister_MFA"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "firstName": "Test",
      "lastName": "User",
      "email": "weakpass@yopmail.com",
      "password": "weak",
      "country": "FR"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9001,
        "message": "Resource validation error"
      }
    }
    assert response.json() == expected_response

def test_tc006_api_call_without_api_key_header():
    """
    Test ID: TC006
    Name: API Call without API Key Header
    Expected Behavior: The API should return a 401 Unauthorized error because the API key is missing.
    """
    url = BASE_URL + "/ocRegister_MFA"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json",
        "x-dreamfactory-session-token": "valid-session-token"
    }
    payload = {
      "firstName": "Test",
      "lastName": "User",
      "email": "noapikey@yopmail.com",
      "password": "Password@123",
      "country": "GB"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 401
    expected_response = {
      "meta": {
        "code": 401,
        "message": "Unauthorized"
      }
    }
    assert response.json() == expected_response

def test_tc007_api_call_with_an_invalid_session_token():
    """
    Test ID: TC007
    Name: API Call with an Invalid Session Token
    Expected Behavior: The API should return an error indicating the session token is invalid.
    """
    url = BASE_URL + "/ocRegister_MFA"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "this-is-an-invalid-token"
    }
    payload = {
      "firstName": "Test",
      "lastName": "User",
      "email": "invalidtoken@yopmail.com",
      "password": "Password@123",
      "country": "JP"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9414,
        "message": "X-Dreamfactory-Session-Token is Invalid"
      }
    }
    assert response.json() == expected_response

def test_tc008_api_call_with_an_expired_session_token():
    """
    Test ID: TC008
    Name: API Call with an Expired Session Token
    Expected Behavior: The API should return an error indicating the session token has expired.
    """
    url = BASE_URL + "/ocRegister_MFA"
    headers = {
        **COMMON_HEADERS,
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "expired-session-token"
    }
    payload = {
      "firstName": "Test",
      "lastName": "User",
      "email": "expiredtoken@yopmail.com",
      "password": "Password@123",
      "country": "AU"
    }
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
      "meta": {
        "code": 400,
        "error": 9413,
        "message": "X-Dreamfactory-Session-Token is expired"
      }
    }
    assert response.json() == expected_response

def test_tc009_api_call_with_an_empty_request_body():
    """
    Test ID: TC009
    Name: API Call with an Empty Request Body
    Expected: Asserts a 200 status with a 400 error code in the response body for an empty payload.
    """
    url = f"{BASE_URL}/ocRegister_MFA"
    headers = {
        "Content-Type": "application/json",
        "x-dreamfactory-api-key": "175208f843081dc7d9addad1e372c51c04c4c3dd54834a500d85955f71742a34",
        "x-dreamfactory-session-token": "valid-session-token",
        **COMMON_HEADERS
    }
    payload = {}
    response = requests.post(url, headers=headers, json=payload)
    assert response.status_code == 200
    expected_response = {
        "meta": {
            "code": 400,
            "error": 9277,
            "message": "Invalid payload"
        }
    }
    assert response.json() == expected_response
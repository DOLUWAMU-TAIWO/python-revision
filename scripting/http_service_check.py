import requests
import json


# -----------------------------------------------------------
#  CONFIG
# -----------------------------------------------------------
BASE_URL = "https://httpbin.org"   # Stable test API that echoes requests


# -----------------------------------------------------------
#  UTILITY: Pretty print JSON safely
# -----------------------------------------------------------
def print_json(response):
    """
    Prints JSON only if valid JSON. Otherwise prints raw text.
    """
    try:
        data = response.json()
        print(json.dumps(data, indent=4))
    except ValueError:
        print("Non-JSON response:")
        print(response.text)


# -----------------------------------------------------------
# 1. BASIC GET REQUEST
# -----------------------------------------------------------
def example_get_basic():
    """
    Sends a GET request with no headers and prints response.
    """
    url = f"{BASE_URL}/get"
    response = requests.get(url)
    print("GET status:", response.status_code)
    print_json(response)


# -----------------------------------------------------------
# 2. GET WITH HEADERS + QUERY PARAMETERS
# -----------------------------------------------------------
def example_get_with_headers():
    """
    Demonstrates:
    - custom headers (User-Agent, API key)
    - query parameters (?search=test&limit=10)
    """
    url = f"{BASE_URL}/get"

    headers = {
        "User-Agent": "pythonclient",
        "X-APIKEY": "12345"
    }

    params = {
        "search": "python",
        "limit": 10
    }

    response = requests.get(url, headers=headers, params=params)
    print("GET with headers status:", response.status_code)
    print_json(response)


# -----------------------------------------------------------
# 3. POST WITH JSON BODY + HEADERS
# -----------------------------------------------------------
def example_post_json():
    """
    Sends JSON data using the `json=` parameter.
    `requests` automatically encodes it into JSON text.
    """
    url = f"{BASE_URL}/post"

    headers = {
        "Content-Type": "application/json",
        "X-APIKEY": "12345"
    }

    data = {
        "name": "Doluwamu",
        "role": "Engineer",
        "active": True
    }

    response = requests.post(url, json=data, headers=headers)
    print("POST status:", response.status_code)
    print_json(response)


# -----------------------------------------------------------
# 4. PUT REQUEST (update entire resource)
# -----------------------------------------------------------
def example_put():
    """
    PUT is used to replace/update the full object.
    JSON format is identical to POST.
    """
    url = f"{BASE_URL}/put"

    data = {
        "task": "update_profile",
        "complete": False
    }

    response = requests.put(url, json=data)
    print("PUT status:", response.status_code)
    print_json(response)


# -----------------------------------------------------------
# 5. PATCH REQUEST (partial update)
# -----------------------------------------------------------
def example_patch():
    """
    PATCH is used to update part of a resource.
    """
    url = f"{BASE_URL}/patch"

    data = {
        "complete": True
    }

    response = requests.patch(url, json=data)
    print("PATCH status:", response.status_code)
    print_json(response)


# -----------------------------------------------------------
# 6. DELETE REQUEST
# -----------------------------------------------------------
def example_delete():
    """
    DELETE is used to remove a resource on the server.
    """
    url = f"{BASE_URL}/delete"

    response = requests.delete(url)
    print("DELETE status:", response.status_code)
    print_json(response)


# -----------------------------------------------------------
# 7. SESSION OBJECT (important for production)
# -----------------------------------------------------------
def example_session_reuse():
    """
    Session keeps:
    - headers
    - cookies
    - TCP connection pooling (faster, recommended)
    """

    session = requests.Session()

    # default headers for all requests in the session
    session.headers.update({
        "User-Agent": "pythonclient",
        "X-APIKEY": "12345"
    })

    # first request
    r1 = session.get(f"{BASE_URL}/get")
    print("Session GET 1:", r1.status_code)
    print_json(r1)

    # second request (faster, reuses same TCP connection)
    r2 = session.get(f"{BASE_URL}/headers")
    print("Session GET 2:", r2.status_code)
    print_json(r2)


# -----------------------------------------------------------
# 8. TIMEOUT + ERROR HANDLING (production best practice)
# -----------------------------------------------------------
def example_timeout_and_error_handling():
    """
    Demonstrates:
    - timeout (prevents hanging)
    - try/except for network errors
    """

    url = f"{BASE_URL}/delay/3"   # waits 3 seconds before responding

    try:
        response = requests.get(url, timeout=1)  # 1-second timeout
        print("Timeout test status:", response.status_code)
        print_json(response)

    except requests.exceptions.Timeout:
        print("Request timed out.")
    except requests.exceptions.RequestException as e:
        print("Network error:", str(e))


# -----------------------------------------------------------
# MAIN RUNNER: RUN ALL EXAMPLES
# -----------------------------------------------------------
if __name__ == "__main__":
    print("\n--- BASIC GET ---")
    example_get_basic()

    print("\n--- GET WITH HEADERS + PARAMS ---")
    example_get_with_headers()

    print("\n--- POST JSON ---")
    example_post_json()

    print("\n--- PUT ---")
    example_put()

    print("\n--- PATCH ---")
    example_patch()

    print("\n--- DELETE ---")
    example_delete()

    print("\n--- SESSION REUSE ---")
    example_session_reuse()

    print("\n--- TIMEOUT + ERROR HANDLING ---")
    example_timeout_and_error_handling()
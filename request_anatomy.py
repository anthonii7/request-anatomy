import json

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def show_anatomy(response):
    """Print everything about one request and its response."""
    request = response.request
    print("=" * 60)
    print(f"{request.method} {request.url}")
    print("=" * 60)

    print("\nREQUEST HEADERS:")
    for name, value in request.headers.items():
        print(f"  {name}: {value}")

    print("\nREQUEST BODY:")
    if request.body:
        body = request.body.decode() if isinstance(request.body, bytes) else request.body
        print(f"  {body}")
    else:
        print("  (none)")

    print(f"\nSTATUS: {response.status_code} {response.reason}")

    print("\nRESPONSE HEADERS:")
    print(f"  Content-Type: {response.headers.get('Content-Type', 'not sent')}")
    print(f"  Content-Length: {response.headers.get('Content-Length', 'not sent')}")

    print("\nRESPONSE BODY:")
    print(json.dumps(response.json(), indent=2))

    ms = response.elapsed.total_seconds() * 1000
    print(f"\nTIME: {ms:.0f} ms\n")


# 1. GET a specific user
response = requests.get(f"{BASE_URL}/users/1", timeout=10)
show_anatomy(response)

# 2. POST a new post
new_post = {"title": "Request anatomy", "body": "Looking inside an HTTP request", "userId": 1}
response = requests.post(f"{BASE_URL}/posts", json=new_post, timeout=10)
show_anatomy(response)

# 3. PATCH a post's title
response = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Updated title"}, timeout=10)
show_anatomy(response)

import requests
import time

API_URL = "https://dummyjson.com/products"
MAX_RESPONSE_TIME_MS = 2000  


start = time.time()
response = requests.get(API_URL)
elapsed_ms = (time.time() - start) * 1000

print("Status Code:", response.status_code)
print("Response Time:", f"{elapsed_ms:.2f} ms")

assert response.status_code == 200, "❌ Invalid Status Code"
assert elapsed_ms < MAX_RESPONSE_TIME_MS, "❌ API took too long"

data = response.json()
assert "products" in data, "❌ Key 'products' missing in response"

print("Products Returned:", len(data["products"]))
print("\n✅ API Test Passed - SLA and Response Structure Verified")

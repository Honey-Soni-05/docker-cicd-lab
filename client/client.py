import requests
import time
import sys

print("Client starting... waiting for server.")
time.sleep(5)

try:
    response = requests.get("http://server:5000")
    print("Response from server:", response.json())

    health = requests.get("http://server:5000/health")
    print("Health check:", health.json())

except Exception as e:
    print("Error connecting to server:", e)
    sys.exit(1)
import json
import os
import urllib.error
import urllib.request

API_KEY = os.environ.get("AIM_API_KEY")
if not API_KEY:
    raise SystemExit("Set AIM_API_KEY first")

payload = {
    "model": "deepseek-v4.1-flash",
    "messages": [{"role": "user", "content": "Hello!"}],
}
request = urllib.request.Request(
    "https://app.aimarketplace.cloud/v1/chat/completions",
    data=json.dumps(payload).encode(),
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    },
)

try:
    with urllib.request.urlopen(request, timeout=120) as response:
        print(json.load(response)["choices"][0]["message"]["content"])
except urllib.error.HTTPError as error:
    raise SystemExit(f"HTTP {error.code}: {error.read().decode(errors='replace')}")

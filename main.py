import json
from url_shortener import URLShortener

api = URLShortener()

# Create short URL
res = json.loads(api.create_short_url(json.dumps({
    "url": "https://google.com",
    "expiry_days": 2
})))

print("Short URL:", res)

code = res["short_url"]

# Redirect
print("Redirect:", api.redirect(json.dumps({
    "code": code
})))

# Stats
print("Stats:", api.get_stats(json.dumps({
    "code": code
})))
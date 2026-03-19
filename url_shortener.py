import json
import string
import random
from datetime import datetime, timedelta

from utils import read_data, write_data


class URLShortener:

    def __init__(self):
        self.data = read_data()

    def _generate_code(self, length=6):
        chars = string.ascii_letters + string.digits

        while True:
            code = ''.join(random.choices(chars, k=length))
            if code not in self.data:
                return code
            


    def create_short_url(self, request: str):
        try:
            data = json.loads(request)

            long_url = data["url"]
            expiry_days = data.get("expiry_days", 7)

            code = self._generate_code()

            self.data[code] = {
                "url": long_url,
                "created_at": datetime.now().isoformat(),
                "expiry": (datetime.now() + timedelta(days=expiry_days)).isoformat(),
                "clicks": 0
            }

            write_data(self.data)

            return json.dumps({"short_url": code})

        except Exception as e:
            return json.dumps({"error": str(e)})
        


    def redirect(self, request: str):
        try:
            data = json.loads(request)
            code = data["code"]

            if code not in self.data:
                raise Exception("Short URL not found")

            url_data = self.data[code]

            if datetime.now() > datetime.fromisoformat(url_data["expiry"]):
                raise Exception("URL expired")

            url_data["clicks"] += 1
            write_data(self.data)

            return json.dumps({"url": url_data["url"]})

        except Exception as e:
            return json.dumps({"error": str(e)})
        
        

    def get_stats(self, request: str):
        try:
            data = json.loads(request)
            code = data["code"]

            if code not in self.data:
                raise Exception("Short URL not found")

            return json.dumps(self.data[code])

        except Exception as e:
            return json.dumps({"error": str(e)})
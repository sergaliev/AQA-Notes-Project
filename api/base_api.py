import requests

class BaseApi:
    BASE_URL = "http://185.240.103.201:8000"

    def _request(self, method, endpoint, note_id=None, token=None, **kwargs):
        if note_id:
            url = f"{self.BASE_URL}/{endpoint}/{note_id}"
        else:
            url = f"{self.BASE_URL}/{endpoint}"
        return requests.request(method, url, headers=self._headers(token=token), **kwargs)

    def _headers(self, token=None):
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/json"
        }
        if token:
            headers["Authorization"] = token

        return headers

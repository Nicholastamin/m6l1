import json, time, base64, requests

class FusionBrainAPI:
    def __init__(self, url, api_key, secret_key):
        self.URL = url
        self.headers = {
            "X-Key": f"Key {api_key}",
            "X-Secret": f"Secret {secret_key}"
        }

    def get_pipeline(self):
        r = requests.get(self.URL + "key/api/v1/pipelines", headers=self.headers)
        r.raise_for_status()
        return r.json()[0]["id"]

    def generate_image(self, prompt):
        pipeline = self.get_pipeline()

        params = {
            "type": "GENERATE",
            "numImages": 1,
            "width": 1024,
            "height": 1024,
            "generateParams": {"query": prompt}
        }

        data = {
            "pipeline_id": (None, pipeline),
            "params": (None, json.dumps(params), "application/json")
        }

        r = requests.post(
            self.URL + "key/api/v1/pipeline/run",
            headers=self.headers,
            files=data
        )
        r.raise_for_status()

        uuid = r.json()["uuid"]

        while True:
            status = requests.get(
                self.URL + f"key/api/v1/pipeline/status/{uuid}",
                headers=self.headers
            ).json()

            if status["status"] == "DONE":
                b64 = status["result"]["files"][0]
                return base64.b64decode(b64.split(",")[-1])

            time.sleep(4)

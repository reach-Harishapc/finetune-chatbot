import json
import requests

url = "https://api.vectorshift.ai/api/pipelines/run"

headers = {
    "Api-Key": "your_api_key",
}

body = {
    "inputs": json.dumps({"testing_bot": "value"}),
    "pipeline_name": "ChatBotGPT",
    "username": "user",
}

response = requests.post(url, headers=headers, data=body)
response = response.json()
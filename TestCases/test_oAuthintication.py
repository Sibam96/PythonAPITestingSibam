import json
import requests
import jsonpath

def test__oauth_api():
    token_url="https://thetestingworldapi.com/Token"
    data = {
        'grant_type': 'password',
        'username': 'admin',
        'password': 'admin123'  # replace with the actual password
    }
    response=requests.post(token_url,data=data)
    API_URL="https://thetestingworldapi.com/api/StDetails/1104"
    response=requests.get(API_URL)
    print(response.text)
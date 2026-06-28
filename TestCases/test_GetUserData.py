import pytest
import requests
import json
import jsonpath


@pytest.mark.smoke
def test_fetch_user_details():
    url = "https://reqres.in/api/users"
    headers = {"x-api-key": "reqres_cc4e5de72cc842d6832a937eb94e4361"}
    response = requests.get(url, headers=headers)
    json_response=json.loads(response.text)
    for i in range(0,3):
        first_name=jsonpath.jsonpath(json_response,"data["+str(i)+".first_name")
        print(first_name[0])




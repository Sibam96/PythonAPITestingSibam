import jsonpath
import requests
import json
import pytest

url="https://reqres.in/api/users"
headers = {"x-api-key": "reqres_cc4e5de72cc842d6832a937eb94e4361"}


@pytest.fixture()
def start_exec():
    global file
    file = open("C:\\Users\\Sibam\\Desktop\\JSON File\\CreateUser.JSON", "r")



@pytest.mark.smoke
def test_create_new_user(start_exec):
    json_input=file.read()
    request_json=json.loads(json_input)
    print(request_json)
    response=requests.post(url,json=request_json,headers=headers)
    assert response.status_code==201

@pytest.mark.sanity
def test_create_other_user(start_exec):
    json_input = file.read()
    request_json = json.loads(json_input)
    print(request_json)
    response = requests.post(url, json=request_json, headers=headers)
    response_json = json.loads(response.text)
    id = jsonpath.jsonpath(response_json, 'id')
    print(id[0])
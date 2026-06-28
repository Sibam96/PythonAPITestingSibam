import jsonpath
import requests
import json

url="https://reqres.in/api/users"
headers = {"x-api-key": "reqres_cc4e5de72cc842d6832a937eb94e4361"}

file=open("C:\\Users\\Sibam\\Desktop\\JSON File\\CreateUser.JSON","r")
json_input=file.read()
request_json=json.loads(json_input)
print(request_json)

response=requests.post(url,json=request_json,headers=headers)
assert response.status_code==201
print(response.headers.get("Content-Length"))
response_json=json.loads(response.text)

id=jsonpath.jsonpath(response_json,'id')
print(id[0])
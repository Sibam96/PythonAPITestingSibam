import jsonpath
import requests
import json

url="https://reqres.in/api/users/2"
headers = {"x-api-key": "reqres_cc4e5de72cc842d6832a937eb94e4361"}

file=open("C:\\Users\\Sibam\\Desktop\\JSON File\\CreateUser.JSON","r")
json_input=file.read()
request_json=json.loads(json_input)
print(request_json)

response=requests.put(url,json=request_json,headers=headers)

response_json=json.loads(response.text)
updated_li=jsonpath.jsonpath(response_json,"updatedAt")
print(updated_li[0])


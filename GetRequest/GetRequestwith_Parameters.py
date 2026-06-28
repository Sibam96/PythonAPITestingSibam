import requests
param={'name':'testingworld','email': 'testingworld8@gmail.com','number': '+91-786543453'}
response=requests.get("https://httpbin.org/get",params=param)
print(response.text)
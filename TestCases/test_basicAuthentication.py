import requests
from requests.auth import HTTPBasicAuth


def  test_with_authentication():
     response=requests.get("https://api.github.com/user", auth=HTTPBasicAuth("sibampaulchowdhury@gmail.com", "Oracle@16/12/1971"))
     print(response.text)
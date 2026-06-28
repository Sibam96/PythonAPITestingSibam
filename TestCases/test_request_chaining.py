import  json
import jsonpath
import requests

def test_add_new_student():
    global id
    API_URL="https://thetestingworldapi.com/api/studentsDetails"
    with open("C:/Users/Sibam/OneDrive/Desktop/TestCases/Addstudent.json", "r") as f:
        json_request = json.load(f)
    response=requests.post(API_URL, json=json_request)
    id=jsonpath.jsonpath(response.json(),'id')
    print(id[0])

def  test_get_details():
    API_URL="https://thetestingworldapi.com/api/studentsDetails/"+str(id[0])
    response=requests.get(API_URL)
    print(response.text)
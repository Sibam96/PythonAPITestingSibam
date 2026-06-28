
import requests
import json
import jsonpath



import requests
import json

def test_add_student_data():
    API_Url = "https://thetestingworldapi.com/api/studentsDetails"

    with open("C:/Users/Sibam/OneDrive/Desktop/TestCases/QA.JSON", "r") as f:
        json_request = json.load(f)

    response = requests.post(API_Url, json=json_request)

    print(response.status_code)
    print(response.text)



def test_update_student_data():
    API_Url = "https://thetestingworldapi.com/api/studentsDetails/10889358"

    with open("C:/Users/Sibam/OneDrive/Desktop/TestCases/QA.JSON", "r") as f:
        json_request = json.load(f)

    response = requests.put(API_Url, json=json_request)

    print(response.status_code)
    print(response.text)


def test_delete_student():
    API_Url = "https://thetestingworldapi.com/api/studentsDetails/10889358"
    response=requests.delete(API_Url)
    print(response.text)

def test_get_student_data():
    API_Url = "https://thetestingworldapi.com/api/studentsDetails/10889358"
    response = requests.get(API_Url, timeout=10)
    json_response=json.loads(response.text)
    print(json_response)
    id=jsonpath.jsonpath(json_response,"data.id")
    print(id)
    assert id==[10889358]



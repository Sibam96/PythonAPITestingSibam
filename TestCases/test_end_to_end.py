import requests
import json
import jsonpath

def test_Add_new_data():
    API_Url = "https://thetestingworldapi.com/api/studentsDetails"

    with open("C:/Users/Sibam/OneDrive/Desktop/TestCases/QA.JSON", "r") as f:
        json_request = json.load(f)

    response = requests.post(API_Url, json=json_request)
    id =jsonpath.jsonpath(response.json(),'id')
    print(id[0])

    tech_api_url="https://thetestingworldapi.com/api/technicalskills"
    with open("C:/Users/Sibam/OneDrive/Desktop/TestCases/TechDetails.JSON", "r") as f:
        json_request = json.load(f)
    json_request['id']=int(id[0])
    json_request['st_id'] = id[0]
    response = requests.post(tech_api_url, json=json_request)
    print(response.text)

    add_api_url = "https://thetestingworldapi.com/api/addresses"
    with open("C:/Users/Sibam/OneDrive/Desktop/TestCases/address.JSON", "r") as f:
        json_request = json.load(f)
    json_request['stId'] = id[0]
    response = requests.post(add_api_url, json=json_request)
    print(response.text)

    final_details="https://thetestingworldapi.com/api/FinalStudentDetails/"+str(id[0])
    response=requests.get(final_details)
    print(response.text)
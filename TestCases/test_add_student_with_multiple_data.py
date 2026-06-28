import requests
import json
import jsonpath
import openpyxl

def test_add_student_with_multiple_data():
    api_url="https://thetestingworldapi.com/api/studentsDetails"
    with open("C:/Users/Sibam/OneDrive/Desktop/TestCases/Addnewstudent.json", "r") as f:
        json_request = json.load(f)
    vk=openpyxl.load_workbook("C:/Users/Sibam/OneDrive/Desktop/TestCases/TestData.xlsx")
    sh= vk['Sheet1']
    rows=sh.max_row

    for i in range(2,rows+1):
        cell_first_name=sh.cell(row=i,column=1)
        cell_middle_name=sh.cell(row=i,column=2)
        cell_last_name=sh.cell(row=i,column=3)
        cell_DOB=sh.cell(row=i,column=4)
        json_request["first_name"]=cell_first_name.value
        json_request["middle_name"]=cell_middle_name.value
        json_request["last_name"]=cell_last_name.value
        if isinstance(cell_DOB.value, (int, float)):
            json_request["date_of_birth"] = str(cell_DOB.value)
        else:
            json_request["date_of_birth"] = cell_DOB.value.strftime("%Y-%m-%d")
        response = requests.post(api_url, json=json_request)
        print(response.text)
        print(response.status_code)
        assert response.status_code == 201





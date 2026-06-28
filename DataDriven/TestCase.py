import requests
import json
import jsonpath
import openpyxl
from . import Library






def test_add_student_with_multiple_data():
    api_url="https://thetestingworldapi.com/api/studentsDetails"
    with open("C:/Users/Sibam/OneDrive/Desktop/TestCases/Addnewstudent.json", "r") as f:
        json_request = json.load(f)

    obj=Library.Common("C:/Users/Sibam/OneDrive/Desktop/TestCases/TestData.xlsx","Sheet1")
    col=obj.fetch_column_count()
    row=obj.fetch_row_count()
    keyList=obj.fetch_key_names()


    for i in range(2,row+1):
        updated_json_request=obj.update_request_with_data(i,json_request,keyList)
        response=requests.post(api_url,json=updated_json_request)
        print(response)



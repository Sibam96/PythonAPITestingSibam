import openpyxl
import datetime

class Common:

    def __init__(self, FileNamepath, Sheetname):
        self.vk = openpyxl.load_workbook(FileNamepath)
        self.sh = self.vk[Sheetname]

    def fetch_row_count(self):
        return self.sh.max_row

    def fetch_column_count(self):
        return self.sh.max_column

    def fetch_key_names(self):
        c = self.sh.max_column
        li = []
        for i in range(1, c+1):
            cell = self.sh.cell(row=1, column=i)
            li.append(str(cell.value) if cell.value is not None else "")
        return li

    def update_request_with_data(self, rowNumber, jsonRequest, keyList):
        c = self.sh.max_column
        updated_request = jsonRequest.copy()

        for i in range(1, c+1):
            cell = self.sh.cell(row=rowNumber, column=i)
            value = cell.value

            # Convert datetime to string
            if isinstance(value, datetime.date):
                updated_request[str(keyList[i-1])] = value.strftime("%Y-%m-%d")
            else:
                updated_request[str(keyList[i-1])] = value

        return updated_request

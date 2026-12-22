from Data_enginering_projects.API_TO_SQL_SERVER.extract_api import extract_api

customers = extract_api()

if customers is not None:
    print("Total Records:", len(customers))
    print("First Customer:", customers[0])
else:
    print("API Extraction Failed.")
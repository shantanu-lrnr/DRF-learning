import requests
import json
URL='http://127.0.0.1:8000/studentapi/'


def get_data(id = None):
    data = {}
    if id:
        data = {'id':id}
    json_data = json.dumps(data)
    r = requests.get(url=URL,data=json_data)
    data = r.json()
    print(data)
    
    
# get_data()

def create_data():
    data={
        'name':'kashi',
        'roll':47,
        'city':'banaras'
        }
    json_data = json.dumps(data)
    r = requests.post(url=URL,data=json_data)
    data = r.json()
    print(data)

# create_data()

def update_data():
    data={
        'id': 9,
        'name':'rohit',
        'roll': 150,
        'city':'banaras'
        }
    json_data = json.dumps(data)
    r = requests.put(url=URL,data=json_data)
    data = r.json()
    print(data)

update_data()   

def delete_data():
    data={'id':7}
    json_data = json.dumps(data)
    r = requests.delete(url=URL,data=json_data)
    data = r.json()
    print(data)

# delete_data()   




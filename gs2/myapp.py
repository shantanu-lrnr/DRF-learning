import requests
import json

URL = 'http://127.0.0.1:8000/stucreate/'

data = {
    'name':'shantanu',
    'roll':101,
    'city':'Meerut'
}
json_data = json.dumps(data)
r = requests.post(data=json_data,url=URL)
print(r)
data = r.json()
print(type(data))





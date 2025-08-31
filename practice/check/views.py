from django.shortcuts import render
import requests
import json

# Create your views here.


def get_data(request):
    r = requests.get(url="http://127.0.0.1:8000/studentapi/")
    all_students = r.json()
    return render(request,'check/show_data.html',{'all_students':all_students})

def get_single_data(request,id):
    r = requests.get(url=f"http://127.0.0.1:8000/studentapi/{id}/")
    student = r.json()
    print(student)
    return render(request,'check/show_single_data.html',{'student':student})

def post_data(request):
    data={
        'name':'gaurav',
        'roll':108,
        'city':'noida',
        'phone': 634567
        }
    
    headers = {'content-Type':'application/json'}
    json_data = json.dumps(data)
    r = requests.post(url="http://127.0.0.1:8000/studentapi/",headers=headers,data=json_data)
    student = r.json()
    print(student)
    return render(request,'check/post_data.html',{'student':student['data']})

def update(request,id):
    data={
        'name':'gaurav sir',
        'roll':106,
        'city':'meerut',
        'phone': 634567
        }
    headers = {'content-Type':'application/json'}
    json_data = json.dumps(data)
    r = requests.put(url=f"http://127.0.0.1:8000/studentapi/{id}/",headers=headers,data=json_data)
    student = r.json()
    print(student)
    return render(request,'check/update.html',{'student':student['data']})

def partial_update(request,id):
    data={
        'name':'gauuav ne',
        'roll':109,
        'city':'bangalore'
        }
    headers = {'content-Type':'application/json'}
    json_data = json.dumps(data)
    r = requests.patch(url=f"http://127.0.0.1:8000/studentapi/{id}/",headers=headers,data=json_data)
    student = r.json()
    print(student)
    return render(request,'check/partial_update.html',{'student':student['data']})


def delete(request,id):
    r = requests.delete(url=f"http://127.0.0.1:8000/studentapi/{id}/")
    res = r.json()
    return render(request,'check/delete.html',res)

    
    
    
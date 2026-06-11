import json 
import requests
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
response = requests.get(url)
data = response.json()

print (f"Name: {data[0]['name']}")
print (f"Email: {data[0]['email']}")
print (f"City: {data[0]['address']['city']}")

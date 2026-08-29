import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
users = response.json()
# print(users)

for user in users:
    print("ID:",user.get("id"))
    print("Name",user.get("name"))
    print("Name",user.get("email"))
    address = user.get("address",{})
    print("city", address.get("city"))
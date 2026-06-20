import requests
url = "https://api.github.com/users/octocat"
response = requests.get(url)
if response.status_code == 200: 
     data = response.json()
     print("\nGithub User Information")
     print("------------------------")
     print("Name:" , data["name"])
     print("Username:" , data["login"])
     print("Public Repositories:",data["public_repos"])
     print("Followers:",data["followers"])
     print("Following:",data["following"])
else:
     print("User not found !")

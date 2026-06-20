import requests
response = requests.get("https://api.github.com")
data = response.json()
print("Github API URL:",
data["current_user_url"])
print("Repository URL:",
data["repository_url"])
import requests
country = input("Enter country name: ")
url = "https://restcountries.com/v3.1/name/{country}"
response = requests.get(url)
if response.status_code == 200:
   print(response.json())
   print("Country:" , data[0]["name"]["common"])
   print("Capital:" , data[0]["capital"][0])
   print("Region:" , data[0]["region"])
   print("Population:" , data[0]["population"])
   print(data)
else:
   print("Country not found")
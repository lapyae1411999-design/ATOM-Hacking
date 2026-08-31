import requests, json, shelve, os

url = "https://store.atom.com.mm/mytmapi/v1/my/all-balance"
with shelve.open("DATA") as d:
    params = {
      'msisdn': f"{d["Msisdn"]}",
      'userid': "6502449",
      'v': "4.14.1"
    }

    headers = {
      'User-Agent': "MyTM/4.13.0/Android/30",
      'Connection': "Keep-Alive",
      'Accept': "application/json",
      'Accept-Encoding': "gzip",
      'device-name': "Xiaomi 2201122C",
      'x-server-select': "production",
      'Authorization': f"Bearer {d["accessToken"]}"
    }

try:
    response = requests.get(url, params=params, headers=headers)
    
except requests.exceptions.ConnectionError:
    print(f"Your phone has\033[31m no internet.\033[0m\n")
    exit()

if response.status_code != 200:
    import access_token
else:
    data = json.loads(response.text)
    os.system("clear")
    print(f"Balance: {data["data"]["attribute"]["mainBalance"]["value"]} ks")

    print(f"DATA: {data["data"]["attribute"]["packsPieData"]["data"]["remaining"]}")
    print(f"VOICE: {data["data"]["attribute"]["packsPieData"]["voice"]["remaining"]}")
    print(f"Sms: {data["data"]["attribute"]["packsPieData"]["sms"]["remaining"]}")
    print(f"Cashback: {data["data"]["attribute"]["packsPieData"]["ett"]["remainingStr"]} ks")

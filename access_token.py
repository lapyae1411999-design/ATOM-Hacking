import requests, shelve
import json, os

url = "https://store.atom.com.mm/mytmapi/v3/my/oauth/refresh-token"

with shelve.open("DATA") as d:

    params = {
      'msisdn': f"{d["Msisdn"]}",
      'userid': "6502449",
      'v': "4.16.2"
    }

    payload = {
      "refresh_token": f"{d["refresh_token"]}"
    }

headers = {
  'User-Agent': "MyTM/4.16.2/Android/33",
  'Connection': "Keep-Alive",
  'Accept-Encoding': "gzip",
  'X-Server-Select': "production",
  'Device-Name': "Xiaomi 23076RA4BC",
  'X-Signature': "6f36a7393bf9aeb78ca21b63e2a8e111d887b88463c4cda407c692ec9c9e33e3",
  'Content-Type': "application/json; charset=UTF-8"
}
try:
    response = requests.post(url, params=params, data=json.dumps(payload), headers=headers)
    
except requests.exceptions.RequestException:
    print(f"There is  no Internet or the ATOM Server's Domain Name cannot be found.\n")
    exit()
    

data = json.loads(response.text)

with shelve.open("DATA") as d:
    d["accessToken"] = data["data"]["attribute"]["token"]

    d["refresh_token"] = data["data"]["attribute"]["refresh_token"]
    
os.system("python Main.py")
exit()
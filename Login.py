import requests, os, json, shelve

os.system("clear")

url1 = "http://store.atom.com.mm/mytmapi/v1/my/local-auth/he-auth"

params1 = {
  'connection-type': "3g",
  'msisdn': "",
  'userid': "-1",
  'v': "4.16.2"
}

headers1 = {
  'User-Agent': "MyTM/4.16.2/Android/33",
  'Connection': "Keep-Alive",
  'Accept-Encoding': "gzip",
  'X-Server-Select': "production",
  'Device-Name': "Xiaomi 23076RA4BC"
}
print("[*] Loading...🔄")

try:
    response = requests.get(url1, params=params1, headers=headers1).text
    
except requests.exceptions.RequestException:
    print(f"There is  no Internet or the ATOM Server's Domain Name cannot be found.\n")
    exit()
    
data1 = json.loads(response)

Msisdn = data1["data"]["attribute"]["msisdn"]
FirstToken = data1["data"]["attribute"]["code"]

url2 = "https://store.atom.com.mm/mytmapi/v1/my/local-auth/he-auth"

params2 = {
  'msisdn': "",
  'userid': "-1",
  'v': "4.16.2"
}

payload2 = {
  "code": f"{FirstToken}",
  "msisdn": f"{Msisdn}"
}

headers2 = {
  'User-Agent': "MyTM/4.16.2/Android/33",
  'Connection': "Keep-Alive",
  'Accept-Encoding': "gzip",
  'X-Server-Select': "production",
  'Device-Name': "Xiaomi 23076RA4BC",
  'X-Signature': "dce16d749419d05519efb7491400d65107f0e7602dfd63e506a7670c96403445",
  'Content-Type': "application/json; charset=UTF-8"
}

try:
    response = requests.post(url2, params=params2, data=json.dumps(payload2), headers=headers2).text

except requests.exceptions.RequestException:
    print(f"There is no Internet or the ATOM Server's Domain Name cannot be found.\n")
    exit()

data2 = json.loads(response)

with shelve.open("DATA") as d:
    d["accessToken"] = data2["data"]["attribute"]["token"]

    d["refresh_token"] = data2["data"]["attribute"]["refresh_token"]
    
    d["Msisdn"] = Msisdn

print(f"[*]\033[33mPhone number: {Msisdn}\033[0m\n")

print("Your information has been saved.\n")
print(data2)

    
    


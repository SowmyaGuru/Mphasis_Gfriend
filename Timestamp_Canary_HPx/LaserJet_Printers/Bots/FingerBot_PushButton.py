import requests
import json

status = "http://192.168.0.234:8080/api/wireless/control?roboname=FingerBot&instance=7a&action=push"
response = requests.get(status)
json_response = json.loads(response.text)
print(json_response)
if json_response['status'] == "success":
     print ("Command to FingerBot instance PUSH is: success")
else:
     print ("Command to FingerBot instance PUSH is: failure")

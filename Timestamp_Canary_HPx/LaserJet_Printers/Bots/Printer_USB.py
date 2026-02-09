import requests
import json
status = "http://10.0.0.246:8080/api/wireless/control?roboname=UsbSwitchBot&instance=UB&action=B1+A2"
response = requests.get(status)
json_response = json.loads(response.text)
print(json_response)
if json_response['status'] == "success":
      print ("Status of USBswitchBot instance ports selection is: success")
else:
      print ("Status of USBswitchBot instance ports selection is: failure")

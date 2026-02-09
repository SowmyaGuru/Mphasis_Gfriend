import requests
import json

status = "http://10.0.0.246:8080/api/wireless/control?roboname=EthFaxSwitchBot&instance=Ea&action=ETH+PORT1"
response = requests.get(status)
json_response = json.loads(response.text)
print(json_response)
if json_response['status'] == "success":
     print ("Status of EthernetFaxSwitchBot instance portsselection is: success")
else:
     print ("Status of EthernetFaxSwitchBot instance portsselection is: failure")
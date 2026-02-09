import requests
import json
# Multibot_MCS65_1b
status = f"http://10.0.0.246:8080/api/wireless/control?roboname=PowerBotMulti&instance=5b&action=off"
pbm_response = requests.get(status)
print(pbm_response)
pbm_json_response = json.loads(pbm_response.text)
print(pbm_json_response)
if pbm_json_response['status'] == "success":
    print("Power off:", pbm_json_response['status'])
else:
    print("Power off Failed")


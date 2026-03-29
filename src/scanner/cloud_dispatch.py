import requests, os
def alert_mothership(event_data):
    url = "https://api.github.com/repos/AVLN75/Sovereign_Mothership_Egg/dispatches"
    headers = {"Authorization": f"token {os.getenv('GH_TOKEN')}", "Accept": "application/vnd.github.v3+json"}
    requests.post(url, json={"event_type": "trigger_build", "client_payload": event_data}, headers=headers)

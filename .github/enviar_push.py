import json
import os
import time

import google.auth.transport.requests
import requests
from google.oauth2 import service_account

time.sleep(10)
info = json.loads(os.environ["CLAVE"])
creds = service_account.Credentials.from_service_account_info(
    info, scopes=["https://www.googleapis.com/auth/firebase.messaging"])
creds.refresh(google.auth.transport.requests.Request())
url = f"https://fcm.googleapis.com/v1/projects/{creds.project_id}/messages:send"
cuerpo = {"message": {"topic": "actualizaciones",
                      "notification": {"title": "Store Almería 53", "body": "Hay una actualización disponible"},
                      "data": {"tipo": "actualizacion"},
                      "android": {"priority": "HIGH"}}}
r = requests.post(url, headers={"Authorization": "Bearer " + creds.token}, json=cuerpo, timeout=30)
print(r.status_code, r.text)
r.raise_for_status()

# Script para verificar se está rodando

import time
import requests

webhook = "https://discord.com/api/webhooks/1470523201346863216/m-lImS9sXSpGgg46zaE0T872inPR51X1WDS8q6bZhvRH5pcBgjqYxggDBbuhpr87sL3J"

while True:
    requests.post(webhook, json={"content": "Estou rodando"})
    time.sleep(5)
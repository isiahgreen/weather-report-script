import requests
import time

city = "Atlanta"
url = f"https://wttr.in/{city}?format=3"


print(requests.get(url).text, time.sleep(30))


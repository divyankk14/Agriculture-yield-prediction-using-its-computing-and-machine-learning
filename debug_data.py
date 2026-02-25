import requests
import time

url = 'https://api.thingspeak.com/channels/3271972/feeds.json?api_key=0RLK3D23ODJI40J4&results=10'

try:
    r = requests.get(url)
    data = r.json()
    feeds = data['feeds']
    print(f"Checking last {len(feeds)} records from ThingSpeak:")
    for f in feeds:
        print(f"Time: {f['created_at']} | N: {f.get('field5')} | P: {f.get('field6')} | K: {f.get('field7')} | Moisture: {f.get('field3')}")
except Exception as e:
    print(f"Error: {e}")

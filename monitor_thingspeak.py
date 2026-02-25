import requests
import time
from datetime import datetime

url_feeds = 'https://api.thingspeak.com/channels/3271972/feeds.json?api_key=0RLK3D23ODJI40J4&results=1'
url_status = 'https://api.thingspeak.com/channels/3271972/feeds.json?api_key=0RLK3D23ODJI40J4&results=0'

print("Monitoring ThingSpeak Channel 3271972 for changes...")
print("Press Ctrl+C to stop.\n")

last_id = None

try:
    for i in range(5):
        # Check Channel Status for last_entry_id
        r_status = requests.get(url_status)
        status_data = r_status.json()
        current_id = status_data['channel']['last_entry_id']
        
        # Check Latest Feed
        r_feeds = requests.get(url_feeds)
        feed_data = r_feeds.json()
        
        if feed_data['feeds']:
            feed = feed_data['feeds'][0]
            timestamp = feed['created_at']
            n = feed.get('field5')
            p = feed.get('field6')
            k = feed.get('field7')
            m = feed.get('field3')
            
            status_msg = "NEW DATA!" if current_id != last_id and last_id is not None else "No change"
            print(f"[{datetime.now().strftime('%H:%M:%S')}] ID: {current_id} | {status_msg}")
            print(f"    Timestamp: {timestamp}")
            print(f"    Data -> N: {n}, P: {p}, K: {k}, Moisture: {m}")
            print("-" * 40)
            
            last_id = current_id
        
        time.sleep(15) # ThingSpeak free tier has 15s limit
except Exception as e:
    print(f"Error: {e}")

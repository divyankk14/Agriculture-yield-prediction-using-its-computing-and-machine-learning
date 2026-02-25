import requests
import pandas as pd

url = 'https://api.thingspeak.com/channels/3271972/feeds.json?api_key=0RLK3D23ODJI40J4&results=20'

try:
    r = requests.get(url)
    feeds = r.json()['feeds']
    df = pd.DataFrame(feeds)
    
    # Select only the relevant fields
    fields = ['created_at', 'field3', 'field5', 'field6', 'field7']
    # Include only if they exist
    available_fields = [f for f in fields if f in df.columns]
    
    print("Latest 20 entries variance check:")
    print(df[available_fields].tail(20))
    
    print("\nSummary Statistics (to see if data is static):")
    # Convert fields to numeric for stats
    numeric_fields = ['field3', 'field5', 'field6', 'field7']
    for nf in numeric_fields:
        if nf in df.columns:
            df[nf] = pd.to_numeric(df[nf], errors='coerce')
    
    print(df[numeric_fields].std()) # Standard deviation = 0 means static
except Exception as e:
    print(f"Error: {e}")

import requests
import json
from datetime import datetime
import os

def fetch_cbb_scoreboard():
    """
    Fetch college basketball scoreboard from ESPN API
    """
    # ESPN's college basketball scoreboard endpoint
    url = "https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard"
    
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise error for bad status codes
        
        data = response.json()
        
        # Create data directory if it doesn't exist
        os.makedirs('data', exist_ok=True)
        
        # Save with timestamp
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'data/scoreboard_{timestamp}.json'
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"✅ Successfully fetched data and saved to {filename}")
        print(f"📊 Found {len(data.get('events', []))} games")
        
        # Print a sample game for verification
        if data.get('events'):
            game = data['events'][0]
            home_team = game['competitions'][0]['competitors'][0]['team']['displayName']
            away_team = game['competitions'][0]['competitors'][1]['team']['displayName']
            print(f"📍 Sample game: {away_team} vs {home_team}")
        
        return data
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching data: {e}")
        return None

if __name__ == "__main__":
    print("🏀 Fetching college basketball data from ESPN...")
    fetch_cbb_scoreboard()
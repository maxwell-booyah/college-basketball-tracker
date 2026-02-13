import requests
import json
from datetime import datetime
import os

def fetch_cbb_rankings():
    """
    Fetch college basketball rankings from ESPN API
    """
    url = "https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/rankings"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        data = response.json()
        
        os.makedirs('data', exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'data/rankings_{timestamp}.json'
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"✅ Successfully fetched rankings and saved to {filename}")
        
        # Print top 5 teams
        if data.get('rankings'):
            print("\n🏆 Top 5 Teams:")
            for ranking in data['rankings'][:1]:
                for i, team in enumerate(ranking['ranks'][:5], 1):
                    team_name = team.get('team', {}).get('displayName') or team.get('team', {}).get('name', 'Unknown')
                    print(f"{i}. {team_name}")
        
        return data
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching rankings: {e}")
        return None

if __name__ == "__main__":
    print("🏆 Fetching college basketball rankings from ESPN...")
    fetch_cbb_rankings()
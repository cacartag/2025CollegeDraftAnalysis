import json
import requests
import os
from time import sleep

def get_all_team_data():
    """Load All32Teams.json and extract team data."""
    with open('All32Teams.json', 'r') as f:
        data = json.load(f)
    
    teams = []
    
    # Navigate through the nested structure
    for sport in data['sports']:
        for league in sport['leagues']:
            for team_entry in league['teams']:
                team = team_entry['team']
                teams.append({
                    'name': team['displayName'],
                    'id': team['id'],
                    'slug': team['slug']
                })
    
    return teams

def scrape_team_roster(team_id, team_name, team_slug):
    """Scrape roster data for a specific team."""
    # ESPN API endpoint for team roster
    url = f"https://site.api.espn.com/apis/site/v2/sports/football/nfl/teams/{team_id}/roster"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error scraping {team_name}: {e}")
        return None

def save_roster_to_file(roster_data, team_name):
    """Save roster data to a file in TeamRosters directory."""
    # Create directory if it doesn't exist
    os.makedirs('TeamRosters', exist_ok=True)
    
    # Clean team name for filename
    filename = team_name.replace(' ', '_').replace('/', '_') + '_roster.json'
    filepath = os.path.join('TeamRosters', filename)
    
    with open(filepath, 'w') as f:
        json.dump(roster_data, f, indent=2)
    
    print(f"Saved roster for {team_name} to {filepath}")

if __name__ == "__main__":
    teams = get_all_team_data()
    print(f"Found {len(teams)} teams. Starting roster scraping...")
    
    for i, team in enumerate(teams, 1):
        print(f"Scraping {i}/{len(teams)}: {team['name']}")
        
        roster_data = scrape_team_roster(team['id'], team['name'], team['slug'])
        
        if roster_data:
            save_roster_to_file(roster_data, team['name'])
        
        # Be respectful to the API
        sleep(1)
import json
import os
from glob import glob

def extract_rookies_from_roster(roster_file_path):
    """Extract rookie players (years = 0) from a team's roster file."""
    try:
        with open(roster_file_path, 'r') as f:
            roster_data = json.load(f)
        
        rookies = []
        
        # Navigate through athletes sections (offense, defense, special teams)
        for position_group in roster_data.get('athletes', []):
            for player in position_group.get('items', []):
                # Check if player is a rookie (years = 0)
                experience = player.get('experience', {})
                if experience.get('years') == 0:
                    rookies.append(player)
        
        return rookies
    
    except Exception as e:
        print(f"Error processing {roster_file_path}: {e}")
        return []

def get_team_name_from_filename(filename):
    """Extract team name from roster filename."""
    # Remove path and '_roster.json' suffix
    base_name = os.path.basename(filename)
    team_name = base_name.replace('_roster.json', '')
    return team_name

def save_rookies_to_file(rookies, team_name):
    """Save rookie data to a file in RookiesEachTeam2025 directory."""
    # Create directory if it doesn't exist
    os.makedirs('RookiesEachTeam2025', exist_ok=True)
    
    # Create filename
    filename = f"{team_name}Rookies2025.json"
    filepath = os.path.join('RookiesEachTeam2025', filename)
    
    # Save rookie data
    with open(filepath, 'w') as f:
        json.dump(rookies, f, indent=2)
    
    print(f"Saved {len(rookies)} rookies for {team_name.replace('_', ' ')} to {filepath}")

def main():
    """Process all team roster files and extract rookies."""
    roster_files = glob('TeamRosters/*_roster.json')
    
    if not roster_files:
        print("No roster files found in TeamRosters directory")
        return
    
    total_rookies = 0
    teams_with_rookies = 0
    
    for roster_file in sorted(roster_files):
        team_name = get_team_name_from_filename(roster_file)
        rookies = extract_rookies_from_roster(roster_file)
        
        if rookies:
            save_rookies_to_file(rookies, team_name)
            total_rookies += len(rookies)
            teams_with_rookies += 1
        else:
            print(f"No rookies found for {team_name.replace('_', ' ')}")
    
    print(f"\nSummary:")
    print(f"Total teams processed: {len(roster_files)}")
    print(f"Teams with rookies: {teams_with_rookies}")
    print(f"Total rookies found: {total_rookies}")

if __name__ == "__main__":
    main()
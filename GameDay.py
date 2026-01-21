import requests
from datetime import date, datetime

today = date.today().strftime("%Y%m%d")
now = datetime.now()


# Define all leagues, their API endpoints, and target teams
leagues = [
    {
        "name": "NFL",
        "url": f"https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard?dates={today}",
        "target_team": "Giants"
    },
    {
        "name": "NBA",
        "url": f"https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates={today}",
        "target_team": "76ers"
    },
    {
        "name": "NCAA",
        "url": f"https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard?dates={today}",
        "target_team": "Gonzaga"
    }
]

response = requests.get("https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball/scoreboard")
data = response.json()


# Loop through each league
for league in leagues:
    print(f"\n===== {league['name']} =====")
    
    response = requests.get(league['url'])
    data = response.json()
    target_team = league['target_team']
    
    if 'events' not in data:
        print(f"No 'events' key found for {league['name']}")
        continue


    for game in data['events']:
        matchup = game['competitions'][0]
        
        team_0 = matchup['competitors'][0]
        team_1 = matchup['competitors'][1]
        
        name_0 = team_0['team']['displayName']
        name_1 = team_1['team']['displayName']
        
        if target_team in name_0 or target_team in name_1:
            game_status = game['status']['type']['shortDetail']
            location = matchup['venue']['fullName']

            if target_team in name_0:
                my_score = team_0['score']
                my_record = team_0.get('records', [{}])[0].get('summary', 'N/A')
                opp_name = name_1
                opp_score = team_1['score']
                opp_record = team_1.get('records', [{}])[0].get('summary', 'N/A')
            else:
                my_score = team_1['score']
                my_record = team_1.get('records', [{}])[0].get('summary', 'N/A')
                opp_name = name_0
                opp_score = team_0['score']
                opp_record = team_0.get('records', [{}])[0].get('summary', 'N/A')
                
            print(f"Date/Status: {game_status}")
            print(f"Location: {location}")
            print(f"{target_team}: {my_score} ({my_record})")
            print(f"Opponent: {opp_name} ({opp_score}) ({opp_record})")
            print("--------------------------------")
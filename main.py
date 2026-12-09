#Samuel Lyon
#IS303 Hilton
# imports
import pandas as pd
from bs4 import BeautifulSoup as bs
import requests as rq
from urllib.parse import urljoin
from teamseason import TeamSeason

#global variables
base_url = "https://www.scrapethissite.com/pages/forms/"
seen_pages = set()
seen_team_seasons = set()
current_url = base_url
teams_list = []
df = pd.DataFrame(columns=["team","year","wins","losses","ot_losses","win_perc","gf","ga","goal_dif", "winning_record"])

#main code
while current_url and current_url not in seen_pages:
    #get the page and add it to the current page set
    seen_pages.add(current_url)
    response = rq.get(current_url, timeout=10)
    response.raise_for_status()
    #make a beatiful soup object to parse through
    soup = bs(response.text, "html.parser")
    #select the teams
    team_cards = soup.select("tr.team")
    for card in team_cards: #iterate through the teams
        #getting the team name, year, wins, losses, ot losses, etc
        team = card.select_one("td.name").get_text(strip=True)

        year = int(card.select_one("td.year").get_text(strip=True))

        record_key = (team, year) #to make sure we don't have duplicate records
        if record_key in seen_team_seasons:
            continue
        seen_team_seasons.add(record_key)

        wins = int(card.select_one("td.wins").get_text(strip=True))

        losses = int(card.select_one("td.losses").get_text(strip=True))

        ot_losses_bs = card.select_one("td.ot-losses").get_text(strip=True)
        if ot_losses_bs == '': #some of the data is non existent, this supports against it
            ot_losses = 0
        elif ot_losses_bs != None:
            ot_losses = card.select_one("td.ot-losses").get_text(strip=True)

        win_perc_succ = card.select_one("td.pct.text-success") #it is either or with these two classes
        win_perc_fail = card.select_one("td.pct.text-danger")
        if win_perc_succ and win_perc_fail == None:
            win_perc = float(card.select_one("td.pct.text-success").get_text(strip=True))
        elif win_perc_succ == None and win_perc_fail:
            win_perc = float(card.select_one("td.pct.text-danger").get_text(strip=True))
        elif win_perc_succ == None and win_perc_fail == None:
            win_perc = 0.00

        gf = int(card.select_one("td.gf").get_text(strip=True))

        ga = int(card.select_one("td.ga").get_text(strip=True))

        #make TeamSeason object and put into list, also make a df and merge with previous df
        team = TeamSeason(team, year, wins, losses, ot_losses, win_perc, gf, ga)
        teams_list.append(team)
        team_dict = team.convert_to_dict()
        new_row = pd.DataFrame([team_dict])
        df = pd.concat([df, new_row], ignore_index=True)
    #getting the next link from the bottom only if we don't reach the end
    next_link = soup.select_one("li a[aria-label*='Next']")
    if next_link == None:
        break
    current_url = urljoin(base_url, next_link["href"])
#make the csv file with all the data
df.to_csv("hockey_team_statistics.csv", index=False)

#call the method to display a summary
TeamSeason.display_summary(TeamSeason, df, teams_list)

"""
Level # 14 Assignment
IS 303 – Hilton
Imagine that someone has asked you to build a report showing how hockey teams have
performed over time. Create a Python program that collects historical hockey team statistics from
the following practice website:
https://www.scrapethissite.com/pages/forms/
The website contains hockey team statistics from multiple seasons and across multiple pages.
Your program should collect the information, create objects to represent the team-season records,
and produce a CSV report.
Create and use a TeamSeason class. Each object should represent one team during one season.
Your class should store information such as:
• Team name
• Year
• Wins
• Losses
• Overtime losses
• Win percentage
• Goals for
• Goals against
The class should also include methods that allow the program to:
• Calculate the team’s goal differential.
• Determine whether the team had a winning record.
• Convert the object into a dictionary for use with Pandas.
Your program should:
• Download the website using Python.
• Use Beautiful Soup to locate the statistics table.
• Continue through the available pages.
• Create one TeamSeason object for each team-season record.
• Store the objects in a list.
• Use the object methods as part of the program’s summary.
• Convert the objects into dictionaries.
• Create a Pandas DataFrame.
• Save the results to hockey_team_statistics.csv.
After collecting the information, display a brief summary that includes:
• The number of records collected.
• The number of team-seasons with winning records.
• The team-season with the most wins.
• The team-season with the highest win percentage.
• The team-season with the greatest goal differential.
Use the web-scraping techniques demonstrated in class, including requests, Beautiful Soup,
loops, functions, and pagination.
Submit:
• Your Python files.
• Your generated hockey_team_statistics.csv file.
"""
# imports
import pandas as pd
from bs4 import BeautifulSoup as bs
import requests as rq
from urllib.parse import urljoin
from teamseason import TeamSeason

#global variables
base_url = "https://www.scrapethissite.com/pages/forms/"
response = rq.get(base_url, timeout=10)
response.raise_for_status()

teams_list = []
df = pd.DataFrame(columns=["team","year","wins","losses","ot_losses","win_perc","gf","ga","goal_dif", "winning_record"])

#main code
#convert the HTML into searchable beautiful soup object
soup = bs(response.text, "html.parser")

pagination_cards = soup.select("div.row.pagination-area li a span")
continue_pagination = pagination_cards[-1].get_text(strip=True)
while continue_pagination == "»":
    team_cards = soup.select("tr.team")
    for card in team_cards:
        team = card.select_one("td.name").get_text(strip=True)

        year = int(card.select_one("td.year").get_text(strip=True))

        wins = int(card.select_one("td.wins").get_text(strip=True))

        losses = int(card.select_one("td.losses").get_text(strip=True))

        ot_losses_bs = card.select_one("td.ot-losses").get_text(strip=True)
        if ot_losses_bs == '':
            ot_losses = 0
        elif ot_losses_bs != None:
            ot_losses = card.select_one("td.ot-losses").get_text(strip=True)

        win_perc_succ = card.select_one("td.pct.text-success")
        win_perc_fail = card.select_one("td.pct.text-danger")
        if win_perc_succ and win_perc_fail == None:
            win_perc = float(card.select_one("td.pct.text-success").get_text(strip=True))
        elif win_perc_succ == None and win_perc_fail:
            win_perc = float(card.select_one("td.pct.text-danger").get_text(strip=True))
        elif win_perc_succ == None and win_perc_fail == None:
            win_perc = 0.00

        gf = int(card.select_one("td.gf").get_text(strip=True))

        ga = int(card.select_one("td.ga").get_text(strip=True))

        team = TeamSeason(team, year, wins, losses, ot_losses, win_perc, gf, ga)
        teams_list.append(team)
        team_dict = team.convert_to_dict()
        new_row = pd.DataFrame([team_dict])
        df = pd.concat([df, new_row], ignore_index=True)
    next_link = soup.select_one("li a[aria-label*='Next']")
    next_url = urljoin(base_url, next_link["href"])
    next_page = rq.get(next_url, timeout=10)
    next_soup = bs(next_page.text, "html.parser")
    soup = next_soup
    pagination_cards = soup.select("div.row.pagination-area li a span")
    continue_pagination = pagination_cards[-1].get_text(strip=True)
df.to_csv("hockey_team_statistics.csv", index=False)

print("Summary:")
print(f"Today we collected {len(teams_list)} records.")
print(f"There are {df["winning_record"].sum()} Team Seasons with winning records.")
most_wins = df.loc[df["wins"].idxmax()]
print(f"The team season with the most wins is {most_wins["wins"]} wins by {most_wins["team"]} in {most_wins["year"]}.")
highest_win_perc = df.loc[df["win_perc"].idxmax()]
print(f"The team season with highest win percentage was the {highest_win_perc["team"]} with a percentage of {highest_win_perc["win_perc"]} in {highest_win_perc["year"]}.")
greatest_goal_dif = df.loc[df["goal_dif"].abs().idxmax()]
print(f"The team season with the greatest goal differential is the {greatest_goal_dif["team"]} in {greatest_goal_dif["year"]} with a differential of {greatest_goal_dif["goal_dif"]}.")

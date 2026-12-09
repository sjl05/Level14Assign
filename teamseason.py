class TeamSeason:
    def winning_record_tf(self, win_perc):
        return win_perc > .5
    def calculate_goal_diff(self, gf, ga):
        return gf - ga
    def __init__(self, team, year, wins, losses, overtime_losses, win_percent, goals_for, goals_against):
        self.team = team
        self.year = year
        self.wins = wins
        self.losses = losses
        self.ot_losses = overtime_losses
        self.win_perc = win_percent
        self.gf = goals_for
        self.ga = goals_against
        self.goal_dif = self.calculate_goal_diff(self.gf, self.ga)
        self.win_record = self.winning_record_tf(self.win_perc)
    def convert_to_dict(self):
        return {"team":self.team,
                "year":self.year,
                "wins":self.wins,
                "losses":self.losses,
                "ot_losses":self.ot_losses,
                "win_perc":self.win_perc,
                "gf":self.gf,
                "ga":self.ga,
                "goal_dif":self.goal_dif,
                "winning_record":self.win_record}
    def display_summary(self, df, teams_list):
        print("Summary:")
        print(f"Today we collected {len(teams_list)} records.")
        print(f"There are {df["winning_record"].sum()} Team Seasons with winning records.")
        most_wins = df.loc[df["wins"].idxmax()]
        print(f"The team season with the most wins is {most_wins["wins"]} wins by {most_wins["team"]} in {most_wins["year"]}.")
        highest_win_perc = df.loc[df["win_perc"].idxmax()]
        print(f"The team season with highest win percentage was the {highest_win_perc["team"]} with a percentage of {highest_win_perc["win_perc"]} in {highest_win_perc["year"]}.")
        greatest_goal_dif = df.loc[df["goal_dif"].idxmax()]
        print(f"The team season with the greatest goal differential is the {greatest_goal_dif["team"]} in {greatest_goal_dif["year"]} with a differential of {greatest_goal_dif["goal_dif"]}.")

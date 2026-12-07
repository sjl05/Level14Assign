class TeamSeason:
    def winning_record_tf(self, win_perc):
        return win_perc > .5
    def calculate_goal_diff(self, wins, losses):
        return wins - losses
    def __init__(self, team, year, wins, losses, overtime_losses, win_percent, goals_for, goals_against):
        self.team = team
        self.year = year
        self.wins = wins
        self.losses = losses
        self.ot_losses = overtime_losses
        self.win_perc = win_percent
        self.gf = goals_for
        self.ga = goals_against
        self.goal_dif = self.calculate_goal_diff(self.wins, self.losses)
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
                "win_dif":self.goal_dif,
                "winning_record":self.win_record}

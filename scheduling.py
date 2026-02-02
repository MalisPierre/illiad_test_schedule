import sys
from datetime import datetime
import os
from db_calls import check_or_create_database, check_or_add_team, add_dev_to_team, check_or_add_dev, add_schedule

class Schedule:
    team:str
    developer:str
    date:datetime

    def __init__(self, team:str, developer: str, date: datetime):
        self.team = team
        self.developer = developer
        self.date = date
 
    def __repr__(self):
        return f"Schedule(team='{self.team}', developer='{self.developer}', date='{self.date}')"


class Scheduling:

    TEAMS = {
        "squad_1": {
            "lead_devs": ["alexandre", "wahid"],
            "developers": ["thierry", "xavier", "guillaume", "nesrine"]
        },
        "squad_2": {
            "lead_devs": ["thibaud", "jean-christophe"],
            "developers": ["olivier", "thierry", "mustapha", "lucile"]
        }
    }

    SCHEDULE = []

    def __init__(self):
        check_or_create_database()
        check_or_add_team("squad_1")
        add_dev_to_team("squad_1", "thierry")
        add_dev_to_team("squad_1", "xavier")
        add_dev_to_team("squad_1", "guillaume")
        add_dev_to_team("squad_1", "nesrine")

        check_or_add_team("squad_2")
        add_dev_to_team("squad_2", "olivier")
        add_dev_to_team("squad_2", "thierry")
        add_dev_to_team("squad_2", "mustapha")
        add_dev_to_team("squad_2", "lucile")

    def __del__(self):
        pass


    def add(self, developer: str, date:str) -> bool:
        team = self._find_team_by_developer(developer=developer)
        if not team:
            raise Exception('Developer not found')
        schedule = Schedule(team=team, developer=developer, date=date)
        self.SCHEDULE.append(schedule)
        add_schedule(developer, date)
        return True

    def list(self):
        print(self.SCHEDULE)

    def _find_team_by_developer(self, developer: str) -> str | None:
        for team, members in self.TEAMS.items():
            if developer in members["lead_devs"] or developer in members["developers"]:
                return team

if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise Exception('Developer and date are required')
    scheduling = Scheduling()
    scheduling.add(developer=sys.argv[1], date=sys.argv[2])
    scheduling.list()
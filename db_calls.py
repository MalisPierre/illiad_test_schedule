import os
import json


def check_or_create_database():
    if os.path.exists("database.json"):
        print("database already exist")
    else:
        create_database()

def create_database():
    data = {
        "devs": {},
    }
    with open("database.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    print("database created")

def save_database(data):
    with open("database.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def check_or_add_team(team_name):
    pass

def add_dev_to_team(team_name, dev_name):
    data = None
    edit = False
    with open("database.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        if not dev_name in data['devs']:
            print(f"creating dev {dev_name}")
            data['devs'][dev_name] = {'teams': {}, 'schedule': []}
            edit = True
        teams = data['devs'][dev_name]["teams"]
        if team_name not in teams:
            print(f"adding team {team_name} to dev")
            data["devs"][dev_name]['teams'][team_name] = True
            edit = True
        if edit:
            save_database(data)


def check_team_has_availability(dev_name, schedule_date):
    return True

def add_schedule(dev_name, schedule_date):
    data = None
    with open("database.json", "r", encoding="utf-8") as f:
        data = json.load(f)
        devs = data["devs"]
        if not dev_name in devs:
            print(f"Error ! dev {dev_name} not found")
            return
        dev = devs[dev_name]
        schedule = dev["schedule"]


        if schedule_date in data['devs'][dev_name]['schedule']:
            print("Cannot add Schedule because dev is busy")
        else:
            if not check_team_has_availability(dev_name, schedule_date):
                print("Cannot add Schedule because of team availability")
            else:
                print('Schedule added')
                edit = True
                data['devs'][dev_name]['schedule'].append(schedule_date)
                save_database(data)

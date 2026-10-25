import json

learner = {
    "name": "Anand Kumar",
    "skills": ["Python", "Machine Learning", "Deep Learning"],
    "week":1
    }


with open("learner.json", "w",encoding="utf-8") as f:
    json.dump(learner, f, indent=4)
    

with open("learner.json", "r",encoding="utf-8") as f:
    load_learner = json.load(f)
    print(load_learner["name"])    
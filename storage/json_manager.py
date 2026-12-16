import json
import os
from models.community import Community
from models.members import Member
from models.report import Report

class JsonManager:
    def __init__(self, filepath="data/db.json"):
        self.filepath =filepath
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        os.makedirs(os.path.dirname(self.filepath),exist_ok=True)
        if not os.path.exists(self.filepath) or os.path.getsize(self.filepath)==0:
            self.save_all([],[],[])

    def load_all(self):
        try:
            with open(self.filepath, "r", encoding="utf-8")as file:
                data=json.load(file)
        except(json.JSONDecodeError,FileNotFoundError):
            data={"communities":[], "members":[],"reports":[]}

        communities =[Community.from_dict(c) for c in data.get("communities", [])]
        members=[Member.from_dict(m) for m in data.get("members",[])]
        reports=[Report.from_dict(r) for r in data.get("reports",[])]

        return communities, members, reports

    def save_all(self,communities, members, reports):
        data={
            "communities":[c.to_dict() for c in communities],
            "members":[m.to_dict() for m in members],
            "reports":[r.to_dict()for r in reports],
        }
        with open(self.filepath, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        

        
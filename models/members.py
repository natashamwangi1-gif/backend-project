from models.base import baseEntity

class Member(baseEntity):
    VALID_ROLES=("Resident", "Admin", "Contractor")

    def __init__(self, name,email, community_id, role="Resident", report_ids=None, entity_id=None):
        super().__init__(entity_id)
        self.name=name
        self.email=email
        self.community_id=community_id
        self.role=role
        self.report_ids=list(report_ids) if report_ids else[]

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self,value):
        if not value or not value.strip():
            raise ValueError("Residents name cannot be empty")
        self._name=value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self,value):
        if not value or "@" not in value:
            raise ValueError("please provide a valid email address")
        self._email=value.strip().lower()

    @property
    def role(self):
        return self._role

    @role.setter
    def role(self, value):
        formatted=value.strip().capitalize()
        if formatted not in self.VALID_ROLES:
            raise ValueError(f"Role must be one of:{', '.join(self.VALID_ROLES)}")
        self._role=formatted

    def support_report(self,report):
        if report.id not in self.report_ids:
            self.report_ids.append(report.id)
            report.add_supporter(self.id)

    def get_supported_reports (self,all_reports):
        return[ r for r in all_reports if r.id in self.report_ids]


    def to_dict(self):
        return{
            "id":self.id,
            "name":self.name,
            "email":self.email,
            "community_id":self.community_id,
            "role":self.role,
            "report_ids":self.report_ids,
        }

    @classmethod
    def from_dict(cls,data):
        return cls(
            name=data["name"],
            email=data["email"],
            community_id=data["community_id"],
            role=data.get("role","resident"),
            report_ids=data.get("report_ids",[]),
            entity_id=data["id"],
        )

    def __str__(self):
        return f"[{self.id}] {self.name} ({self.role}) -{self.email}"
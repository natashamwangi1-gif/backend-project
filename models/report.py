from models.base import baseEntity

class Report(baseEntity):
    VALID_STATUSES=("Open", "In Progress", "Resolved")

    def __init__(self,title,description,community_id, author_id, status="Open",supporter_ids=None,entity_id=None,):
        
        super().__init__(entity_id)
        self.title=title
        self.description=description
        self.community_id=community_id
        self.author_id=author_id
        self.status=status
        self.supporter_ids=list(supporter_ids) if supporter_ids else[]

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self,value):
        if not value or not value.strip():
            raise ValueError("report title cannot be empty")
        self._title=value.strip()

    @property
    def description (self):
        return self._description

    @description.setter
    def description(self,value):
        if not value or not value.strip():
            raise ValueError("report description cannot be empty")
        self._description=value.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self,value):
        formatted =value.strip().title()
        if formatted not in self.VALID_STATUSES:
            raise ValueError(f"status must not be one of:{', '.join(self.VALID_STATUSES)}")
        self._status=formatted

    def add_supporter(self,member_id):
        if member_id not in self.supporter_ids:
            self.supporter_ids.append(member_id)

    def to_dict(self):
        return {
            "id":self.id,
            "title":self.title,
            "description":self.description,
            "community_id":self.community_id,
            "author_id":self.author_id,
            "status":self.status,
            "supporter_ids":self.supporter_ids,
        }

    @classmethod
    def from_dict(cls,data):
        return cls(
            title=data["title"],
            description=data["description"],
            community_id=data["community_id"],
            author_id=data["author_id"],
            status=data.get("status","open"),
            supporter_ids=data.get("supporter_ids",[]),
            entity_id=data["id"],
        )    
    def __str__(self):
        return f"[{self.id}] {self.title} |status: {self.status} |upvotes:{len(self.supporter_ids)}"


    

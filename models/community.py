from models.base import baseEntity

class Community(baseEntity):
    def __init__(self, name, location, entity_id=None):
        super().__init__(entity_id)
        self.name =name
        self.location=location

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self,value):
        if not value or not value.strip():
            raise ValueError("Community name cannot be empty")
        self._name=value.strip()

    @property
    def location(self):
        return self._location   

    @location.setter
    def location(self,value):
        if not value or not value.strip():
            raise ValueError("location cannot be empty")
        self._location=value.strip()

    def get_members(self, all_members):
        return[m for m in all_members if m.community_id == self.id]

    def get_reports(self, all_reports):
            return[r for r in all_reports if r.community_id == self.id]

    def to_dict(self):
        return{
            "id":self.id,
            "name":self.name,
            "location":self.location,
        }

    @classmethod
    def from_dict(cls,data):
        return cls(
            name=data["name"],
            location=data["location"],
            entity_id=data["id"],
        )
    def __str__(self):
        return f"[{self.id}] {self.name} ({self.location})"
        
    
    

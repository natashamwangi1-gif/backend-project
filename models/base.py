import uuid
from abc import ABC, abstractmethod

class baseEntity(ABC):
    def __init__(self, entity_id=None):
        self._id=str(entity_id) if entity_id else uuid.uuid4().hex[:8]

    @property
    def id(self):
        return self._id

    @abstractmethod
    def to_dict(self):
        pass
       
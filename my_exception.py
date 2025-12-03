class IDError(Exception):
    def __init__(self, contact_id: int):
        self.id = contact_id

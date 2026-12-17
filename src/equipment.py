class Equipment:
    def __init__(self, inv_id: str, name: str, category: str, status: str = "На складе"):
        self.inv_id = inv_id
        self.name = name
        self.category = category
        self.status = status
        self.owner = None

    def assign(self, employee: str):
        self.owner = employee
        self.status = "В эксплуатации"

    def repair(self):
        self.status = "В ремонте"

    def write_off(self):
        self.owner = None
        self.status = "Списано"

import datetime


class Expense:
    def __init__(self, name, category, amount, date=None):
        self.name = name
        self.category = category
        self.amount = amount
        # Default to today's date if none is provided
        self.date = date if date else datetime.date.today().strftime("%Y-%m-%d")

    def __repr__(self):
        return f"<Expense: [{self.date}] {self.name}, {self.category}, ${self.amount:.2f}>"

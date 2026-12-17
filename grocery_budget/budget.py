class Budgetplanner:
    def __init__(self, budget=0):
        self.budget = budget

    def set_budget(self, budget):
        self.budget = budget

    def get_budget(self):
        return self.budget
    
    def check_budget(self, total_amount):
        if total_amount > self.budget:
            print("exceeded your budget.")
        else:
            print("within your budget.")
class Budgetplanner:
    def __init__(self, budget=0):
        self.__budget = budget

    def set_budget(self, budget):
        self.__budget = budget

    def get_budget(self):
        return self.__budget
    
    
    def check_budget(self, total_amount):
        ans=0
        if total_amount > self.__budget:
            ans=self.__budget-total_amount
            print(ans)
            print("exceeded your budget.")
        else:
            ans=self.__budget-total_amount
            print(ans)
            print("within your budget.")
"""Additional financial calculations for ExpenseFlow."""
from analytics import Analytics


class FinancialCalculations(Analytics):
    def summary(self):
        income, expenses, balance = self.totals()
        return {
            'income': income,
            'expenses': expenses,
            'balance': balance,
            'savings_rate': round(balance / income * 100, 2) if income > 0 else 0.0,
        }

    def budget_status(self, budget, category=None):
        budget = float(budget)
        if budget < 0:
            raise ValueError('Budget must not be negative')
        rows = self.df
        if category is not None:
            rows = rows[rows['Category'] == category]
        _, spent, _ = self.totals(rows)
        return {
            'budget': budget,
            'spent': spent,
            'remaining': budget - spent,
            'over_budget': spent > budget,
            'usage_percent': spent / budget * 100 if budget else None,
        }

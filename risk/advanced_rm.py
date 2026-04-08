
class AdvancedRiskManager:
    def __init__(self, balance):
        self.start_balance = balance
        self.balance = balance
        self.loss_streak = 0
        self.mode = "normal"

    def update(self, pnl):
        self.balance += pnl

        if pnl < 0:
            self.loss_streak += 1
        else:
            self.loss_streak = 0

        self.update_mode()

    def get_drawdown(self):
        return (self.start_balance - self.balance) / self.start_balance

    def update_mode(self):
        dd = self.get_drawdown()

        if self.loss_streak >= 5 or dd >= 0.1:
            self.mode = "recovery"
        elif self.loss_streak >= 2 or dd >= 0.05:
            self.mode = "defensive"
        else:
            self.mode = "normal"

    def get_risk(self):
        if self.mode == "normal":
            return 0.04
        elif self.mode == "defensive":
            return 0.02
        else:
            return 0.01

    def calc_size(self, price):
        return round((self.balance * self.get_risk()) / price, 3)

class MooreMachine:
    max_balance = 47

    prices = {
        "B1": 20,
        "B2": 15,
        "B3": 12
    }

    coins = {
        "P1": 1,
        "P2": 2,
        "P3": 5
    }

    def __init__(self):
        # Состояние автомата: (баланс, выходное действие)
        self.state = (0, ("None"))

    def get_output(self):
        return self.state[1]

    def get_balance(self):
        return self.state[0]

    # Обрабатывает входной сигнал и переводит автомат в новое состояние
    def process_input(self, signal):

        balance = self.get_balance()

        # Внесение монеты
        if signal in self.coins:
            coin = self.coins[signal]
            new_balance = balance + coin

            self.state = (new_balance, ("A0",)) if new_balance <= self.max_balance else (balance, ("R1",))

        # Покупка товара
        elif signal in self.prices:
            price = self.prices[signal]

            if balance >= price:
                change = balance - price

                if signal == "B1":
                    self.state = (0, ("G1", f"R2 ({change} руб.)")) if change else (0, ("G1",))
                elif signal == "B2":
                    self.state = (0, ("G2", f"R2 ({change} руб.)")) if change else (0, ("G2",))
                else:
                    self.state = (0, ("G3", f"R2 ({change} руб.)")) if change else (0, ("G3",))
            else:
                self.state = (balance, ("E0",))
        # Отмена покупки
        elif signal == "C1":
            if balance:
                self.state = (0, ("R3",))
            else:
                self.state = (0, ("None",))
        else:
            raise ValueError

        return self.get_output()

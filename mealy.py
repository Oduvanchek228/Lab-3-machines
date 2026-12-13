class MealyMachine:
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
        self.balance = 0

    def get_balance(self):
        return self.balance

    # Обрабатывает входной сигнал, изменяет состояние и возвращает действие
    def process(self, input):
        # Внесение монеты
        if input in self.coins:
            coin = self.coins[input]

            if self.balance + coin <= self.max_balance:
                self.balance += coin
                return "A0"
            return "R1"

        # Покупка товара
        elif input in self.prices:
            price = self.prices[input]

            if self.balance >= price:
                change = self.balance - price

                self.balance = 0

                if input == "B1":
                    return f"G1, R2 ({change} руб.)" if change else "G1"
                elif input == "B2":
                    return f"G2, R2 ({change} руб.)" if change else "G2"
                return f"G3, R2 ({change} руб.)" if change else "G3"
            else:
                return "E0"

        # Отмена покупки
        elif input == "C1":
            if self.balance:
                self.balance = 0
                return "R3"
            return "None"

        else:
            raise ValueError

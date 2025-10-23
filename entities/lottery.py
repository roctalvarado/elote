import random

class Lottery:
    def __init__(self, value1, value2, value3):
        self.value1 = value1
        self.value2 = value2
        self.value3 = value3

    def is_winner(self) -> bool:
        number = random.randint(1, 100)
        v1 = int(self.value1)
        v2 = int(self.value2)
        v3 = int(self.value3)
        
        if number == v1 or number == v2 or number == v3:
            result = True
        else:
            result = False

        return result, number
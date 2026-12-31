# for testing
start_cell = (3, 5)
row, column = start_cell

def add_numbers(first_number, second_number):
    total = first_number + second_number
    return total


answer = add_numbers(4, 7)
print(answer)


class Counter:
    def __init__(self):
        self.value = 0

    def increase(self):
        self.value += 1


score_counter = Counter()
score_counter.increase()
print(score_counter.value)
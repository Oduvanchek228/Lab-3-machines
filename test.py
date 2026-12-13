from moore import MooreMachine
from mealy import MealyMachine
import timeit

events = [
    "P3",
    "P3",
    "P3",
    "B2",
    "P2",
    "B3",
    "P1",
    "P2",
    "C1",
    "P3",
    "P3",
    "P3",
    "P3",
    "P3",
    "P3",
    "P3",
    "P3",
    "P3",
    "P3"
]


def test_moore():
    machine = MooreMachine()

    for event in events:
        machine.process_input(event)
        machine.get_output()


def test_mealy():
    machine = MealyMachine()

    for event in events:
        machine.process(event)


number = 10000
repeat = 5

moore_times = timeit.repeat(
    test_moore,
    number=number,
    repeat=repeat
)

mealy_times = timeit.repeat(
    test_mealy,
    number=number,
    repeat=repeat
)

moore_avg = sum(moore_times) / repeat
mealy_avg = sum(mealy_times) / repeat

print("Результаты тестирования:")
print(f"Автомат Мура: {moore_avg:.6f} секунд")
print(f"Автомат Мили: {mealy_avg:.6f} секунд")

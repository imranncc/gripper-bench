from allocation import allocate
from drive import Drive, Plate


def report(stock):
    for choice in allocate(Drive(),Plate(),stock):
        first, second = choice.left.centres[1:-1]
        yield f"{choice.left.teeth[1:-1]} | {choice.right.teeth[1:-1]} | {first} / {second} mm"


if __name__ == "__main__":
    for row in report((17,18,18,19,36)):
        print(row)

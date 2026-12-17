class Countdown:
    def __init__(self, start):
        self.current = start

    # Returns the iterator object itself
    def __iter__(self):
        return self

    # Returns the next number
    def __next__(self):
        if self.current <= 0:
            raise StopIteration

        value = self.current
        self.current -= 1
        return value


for n in Countdown(3):
    print(n)

print("Lift off!")
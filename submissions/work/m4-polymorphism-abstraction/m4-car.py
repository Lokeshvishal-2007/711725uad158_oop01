class Engine:
    def __init__(self):
        self.running = False

    def start(self):
        self.running = True
        return "engine on"

    def stop(self):
        self.running = False
        return "engine off"


class ElectricMotor:
    def __init__(self):
        self.running = False

    def start(self):
        self.running = True
        return "motor humming"

    def stop(self):
        self.running = False
        return "motor off"


class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine

    def start(self):
        return f"{self.brand}: {self.engine.start()}"

    def stop(self):
        return f"{self.brand}: {self.engine.stop()}"

    @property
    def running(self):
        return self.engine.running


car = Car("Tata", Engine())
print(car.start())
print(car.running)
print(car.stop())

ev = Car("Nexon EV", ElectricMotor())
print(ev.start())
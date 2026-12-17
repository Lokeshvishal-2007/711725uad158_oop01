class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    # Celsius getter
    @property
    def celsius(self):
        return self._celsius

    # Celsius setter
    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero")
        self._celsius = value

    # Fahrenheit getter
    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    # Fahrenheit setter
    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5 / 9


t = Temperature(25)

print(t.fahrenheit)

t.fahrenheit = 212

print(t.celsius)
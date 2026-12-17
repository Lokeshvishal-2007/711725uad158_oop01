from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    # Return the next traffic light
    def next(self):
        sequence = {
            Light.RED: Light.GREEN,
            Light.GREEN: Light.AMBER,
            Light.AMBER: Light.RED
        }

        return sequence[self]

    # Return duration in seconds
    @property
    def seconds(self):
        durations = {
            Light.RED: 30,
            Light.GREEN: 25,
            Light.AMBER: 5
        }

        return durations[self]


light = Light.RED

for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()
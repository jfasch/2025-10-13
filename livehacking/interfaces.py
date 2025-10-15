import abc
import sys

class Sensor(abc.ABC):
    @abc.abstractmethod
    def get_temperature(self) -> float:
        assert False, 'hier noch brav sein'

class ConstantSensor(Sensor):
    def __init__(self, value):
        self.value = value

    def get_temperature(self):
        return self.value

import random
class RandomSensor(Sensor):
    def __init__(self, lo, hi):
        self.lo = lo
        self.hi = hi

    def get_temperature(self):
        return random.uniform(self.lo, self.hi)

class BrokenSensor(Sensor):
    def getTemperature(self):
        return 666.42


sensors = {
    'my-const': ConstantSensor(36.5),
    'my-random': RandomSensor(34.3, 41.7),
    'my-broken': BrokenSensor(),
}
for sensor in sensors.values():
    if not hasattr(sensor, 'get_temperature'):
        print('das wird nie gehen')
        sys.exit(1)

# hier kommen wir lange nicht her!!

for i in range(5):
    for name, s in sensors.items():
        temperature = s.get_temperature()         # <--- using a duck
        print(f'#{i} {name}: {temperature}')

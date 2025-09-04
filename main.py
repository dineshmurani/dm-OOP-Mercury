class Mercury:
    boiling_temperature = 356.7
    freezing_temperature = -38.83

    def __init__(self, temperature):
        self.temperature = temperature

    def state(self):
        if self.temperature <= self.freezing_temperature:
            return 'solid'
        elif self.freezing_temperature < self.temperature < self.boiling_temperature:
            return 'liquid'
        else:
            return 'gas'

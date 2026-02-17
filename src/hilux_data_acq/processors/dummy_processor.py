class Dummy_Processor:
    initial_value = None
    
    def __init__(self):
        self._value = self.initial_value

    def put(self, data):
        self._value = data

    def get(self, *args, **kwargs):
        return self._value

    def reset(self):
        self._value = self.initial_value

    

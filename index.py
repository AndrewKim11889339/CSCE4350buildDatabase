class Index:
    def __init__(self):
        self.data = []
    # add to set
    def set(self, key, value):
        for entry in self.data:
            if entry[0] == key:
                entry[1] = value
                return
        self.data.append((key, value))
    # check set
    def get(self, key):
        for entry in self.data:
            if entry[0] == key:
                return entry[1]
        return None
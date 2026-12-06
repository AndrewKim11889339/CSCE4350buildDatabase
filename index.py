#ak2555 Andrew Kim
#Create Index to use as 2d array
class Index:
    def __init__(self):
        self.data = []
        
    # update and store index data
    def set(self, key, value):
        for entry in self.data:
            if entry[0] == key:
                entry[1] = value
                return
        self.data.append([key, value])
        
    # look up index data based on key
    def get(self, key):
        for entry in self.data:
            if entry[0] == key:
                return entry[1]
        return None

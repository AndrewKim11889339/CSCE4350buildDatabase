#ak2555 Andrew Kim
#Create Index to use as the structure for the database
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
    
    # delete from the index based off key
    def delete(self, key):
        for entry in self.data:
            if entry[0] == key:
                self.data.remove(entry)
                return 1
        return 0

    # return t/f if it exists
    def exists(self, key):
        for entry in self.data:
            if entry[0] == key:
                return 1
        return 0
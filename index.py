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

    # range of all keys like example: a-d or p-z
    def range(self, start, end):
        # handle just in case boundaries are empty string
        if start == '""':
            start = ""
        if end == '""':
            end = ""
            
        # find and store only matching keys
        keys = []
        for entry in self.data:
            key = entry[0]
            if (start == "" or key >= start) and (end == "" or key <= end):
                keys.append(key)

        # remove everything before the starting key and after end key
        if start in keys:
            keys = keys[keys.index(start):]
        if end in keys:
            keys = keys[:keys.index(end) + 1]

        # handle empty string start by filtering keys to only same length as end
        if start == "" and end != "":
            filtered_keys = []
            #create temp list to only get only wanted keys
            for k in keys:
                if len(k) == len(end):
                    filtered_keys.append(k)
            keys = filtered_keys
            
        # handle empty string end by filtering keys to only same length as start
        if end == "" and start != "":
            filtered_keys = []
            #create temp list to only get needed keys
            for k in keys:
                if len(k) == len(start):
                    filtered_keys.append(k)
            keys = filtered_keys
            
        # Return after every check and sort by alphabetical
        keys.sort()
        return keys
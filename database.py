#ak2555 Andrew Kim
from index import Index
from DBfile import DBFile
#Create database class
class Database:
    def __init__(self):
        self.index = Index()
        self.dbfile = DBFile()
        self.loadfile()
    
    #allows for the CLI to remember what's already on the file as soon as it starts
    def loadfile(self):
        records = self.dbfile.load()
        for r in records:
            command = r[0]
            # add the things that need to be added
            if command == "SET":
                key = r[1]
                value = r[2]
                self.index.set(key, value)
            # remove the things that need to be removed
            elif command == "DEL":
                key = r[1]
                self.index.delete(key)
                


    #create basic SET <key> <value> function + on file
    def set(self, key, value):
        self.dbfile.append(["SET", key, value])
        self.index.set(key, value)
        
    
    #create basic GET <key> function
    def get(self, key):
        return self.index.get(key)
    
    # delete from the database based off key
    def delete(self, key):
        if self.index.exists(key) == 1:
            self.dbfile.append(["DEL", key])
            return self.index.delete(key)

    # check if key exists
    def exists(self, key):
        return self.index.exists(key)

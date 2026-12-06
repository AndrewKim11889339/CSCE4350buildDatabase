#ak2555 Andrew Kim
from index import Index
from createDB import create_database
#Create database class
class Database:
    def __init__(self):
        self.index = Index()
        self.dbfile = create_database()
        
    #create basic SET <key> <value> function + on file
    def set(self, key, value):
        self.index.set(key, value)
        self.dbfile.append(["SET", key, value])
    
    #create basic GET <key> function
    def get(self, key):
        return self.index.get(key)
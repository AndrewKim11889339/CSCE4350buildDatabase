#ak2555 Andrew Kim
from index import Index

#Create database class
class Database:
    def __init__(self):
        self.index = Index()
        
    #create basic SET <key> <value> function
    def set(self, key, value):
        self.index.set(key, value)
    
    #create basic GET <key> function
    def get(self, key):
        return self.index.get(key)
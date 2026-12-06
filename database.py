#ak2555 Andrew Kim
from index import Index

class Database:
    def __init__(self):
        self.index = Index()

    def set(self, key, value):
        self.index.set(key, value)

    def get(self, key):
        return self.index.get(key)
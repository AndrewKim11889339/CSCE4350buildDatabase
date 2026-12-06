#ak2555 Andrew Kim
# Where all the main parts of the functions that are run in main.py are going to be run for
from index import Index
from DBfile import DBFile
import time
import math
import copy
#Create database class
class Database:
    def __init__(self):
        self.index = Index()
        self.dbfile = DBFile()
        self.expirations = Index()
        self.transaction = False
        self.transaction_records = []
        self.index_backup = None
        self.expirations_backup = None
        self.loadfile()
    
    #allows for the CLI to remember what's already on the file as soon as it starts
    def loadfile(self):
        records = self.dbfile.load()
        for r in records:
            self.process_record(r)
        # check all the files that might need to be removed cause expire
        for e in self.expirations.data[:]:
            self.is_expired(e[0])


    #create basic SET <key> <value> function + on file
    def set(self, key, value):
        self.save_record(["SET", key, value])
        self.index.set(key, value)
        self.expirations.delete(key)
    
    #create basic GET <key> function
    def get(self, key):
        #check expired 
        if self.is_expired(key):
            return None
        return self.index.get(key)
    
    # delete from the database based off key
    def delete(self, key):
        if self.index.exists(key) == 1:
            self.save_record(["DEL", key])
            self.expirations.delete(key)
            return self.index.delete(key)
        return 0

    # check if key exists
    def exists(self, key):
        #check expired
        if self.is_expired(key):
            return 0
        return self.index.exists(key)

    # SET command but multiple times
    def mset(self, pairs):
        for i in range(0, len(pairs), 2): # skip every 2 to get the right pairs
            key = pairs[i]
            value = pairs[i + 1]
            self.set(key, value)
    
    # GET command but multiple times and return a list of all the values only
    def mget(self, keys):
        values = []
        for key in keys:
            value = self.get(key)
            values.append(value)
        return values
    
    # check expire status 
    def is_expired(self, key):
        expiration = self.expirations.get(key)
        # if no expiration then no expiration
        if expiration is None:
            return False
        # if key is not expired do nothing but if expired delete
        if time.time() >= expiration:
            self.index.delete(key)
            self.expirations.delete(key)
            return True
        return False
        
    # make a key expire after x time
    def expire(self, key, seconds):
        #check key exist
        if self.exists(key) == 0:
            return 0
        # find expiration datetime after seconds and add expiration date
        expiration = time.time() + seconds
        self.save_record(["EXPIRE", key, expiration])
        self.expirations.set(key, expiration)
        # remove key if expired
        self.is_expired(key)
        return 1
    
    # Return the remaining lifetime of a key
    def ttl(self, key):
        # check key exist
        if self.exists(key) == 0:
            return -2
        expiration = self.expirations.get(key)
        # if no expiration return
        if expiration is None:
            return -1
        # Calculate the remaining time in seconds and round up and return
        remaining = expiration - time.time()
        return max(0, math.ceil(remaining))
    
        
    # get all keys that match the range requirements
    def range(self, start, end):
        # check all the keys and only give the ones that match
        keys = self.index.range(start, end)
        results = []
        for key in keys:
            #check for expiration too
            if not self.is_expired(key):
                results.append(key)
        return results
    
    #start transaction block
    def begin(self):
        if self.transaction: #check if active
            return False
        #backups of current things
        self.index_backup = copy.deepcopy(self.index.data)
        self.expirations_backup = copy.deepcopy(self.expirations.data)
    
        # list for operations and activate
        self.transaction_records = []
        self.transaction = True
        return True
    
    # allows for record saving of transactions
    def save_record(self, record):
        # store active transactions in memory and saves operations to file
        if self.transaction:
            self.transaction_records.append(record)
        else:
            self.dbfile.append(record)
            
    # save changes to data.db and discard backup
    def commit(self):
        if not self.transaction: # check if active
            return False
        # save all pending operations as one record 
        self.dbfile.append(["COMMIT", self.transaction_records])
        # remove backups and deactivate transaction and clear pending operations
        self.transaction_records = []
        self.index_backup = None
        self.expirations_backup = None
        self.transaction = False
        return True
    
    # discard changes to data.db and resotre backup
    def abort(self):
        if not self.transaction: # check if active
            return False
        # Restore the items from backup
        self.index.data = self.index_backup
        self.expirations.data = self.expirations_backup
        # remove backups and deactivate transaction and clear pending operations
        self.transaction_records = []
        self.index_backup = None
        self.expirations_backup = None
        self.transaction = False
        return True
    
    # allow for
    def process_record(self, r):
        command = r[0]
        # add the things that need to be added
        if command == "SET":
            key = r[1]
            value = r[2]
            self.index.set(key, value)
            self.expirations.delete(r[1])
        # remove the things that need to be removed
        elif command == "DEL":
            key = r[1]
            self.index.delete(key)
            self.expirations.delete(r[1])
        # adds the expiration timestamp to file
        elif command == "EXPIRE":
            self.expirations.set(r[1], r[2])
        #process transactions and apply all operations
        elif command == "COMMIT":
            records = r[1]
            for record in records:
                self.process_record(record)
#ak2555 Andrew Kim
# Everything when it comes to actually involving the file data.db will go here
import os
import json


class DBFile:

    # file named data.db
    def __init__(self, filename="data.db"):
        #self.filename = filename
        # save file to the same location as files
        self.filename = os.path.join(os.path.dirname(os.path.abspath(__file__)), filename)

    # make append only function
    def append(self, record):
        #open in append mode
        with open(self.filename, "a", encoding="utf-8") as file:
            
            #append as json
            file.write(json.dumps(record) + "\n")
            
    def load(self):
        records = []
        #empty
        if not os.path.exists(self.filename):
            return records
        #reads file and puts all records into a list and returns
        with open(self.filename, "r", encoding="utf-8") as file:
            for line in file:
                if not line.endswith("\n"):
                    break
                if line.strip():
                    record = json.loads(line)
                    records.append(record)
        return records
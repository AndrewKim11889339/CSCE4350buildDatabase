
import os
import json


class create_database:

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
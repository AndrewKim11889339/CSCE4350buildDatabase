#ak2555 Andrew Kim
from database import Database


def main():
    #create database
    #BEFORE START -------------------------------------------------
    db = Database()
    while True:
        try:
            #read entire command
            line = input().strip()
        except EOFError:
            break 
        
        # if no command because stripped
        if line == "":
            continue
        
        # split into different parts 
        parts = line.split()
        
        
        #Basic -------------------------------------------------
        
        # SET Function
        if parts[0] == "SET" and len(parts) == 3:
            db.set(parts[1], parts[2])
            print("OK")
            continue
        
        # GET Function
        elif parts[0] == "GET" and len(parts) == 2:
            check = db.get(parts[1])
            if check == None:
                pass
            else:
                print(check)
            continue
        
        # EXIT Function
        elif parts[0] == "EXIT" and len(parts) == 1:
            break
        
        #Deletion & Existence -------------------------------------------------
        
        # DEL Function
        elif parts[0] == "DEL" and len(parts) == 2:
            print(db.delete(parts[1]))
            continue
        
        #EXISTS Function
        elif parts[0] == "EXISTS" and len(parts) == 2:
            print(db.exists(parts[1]))
            continue
        
        #Multi-ops -------------------------------------------------
        # so there should be either 3 or 5 or 7 or in that order so 1 + 2x = length
        # should also be key value pairs
        # MSET Function
        elif parts[0] == "MSET" and len(parts) >= 3 and len(parts) %2 == 1:
            db.mset(parts[1:]) 
            print("OK")
            continue
        
        # MGET Function
        # everything must be keys other than the first statement
        elif parts[0] == "MGET" and len(parts) >= 2:
            values = db.mget(parts[1:])
            for v in values:
                if v is None:
                    print()
                else:
                    print(v)
            continue
        
        #Expiration -------------------------------------------------
        elif parts[0] == "EXPIRE" and len(parts) == 2:
            pass
        elif parts[0] == "TTL" and len(parts) == 2:
            pass
        
        #Range queries -------------------------------------------------
        elif parts[0] == "RANGE" and len(parts) == 2:
            pass
        
        #Transactions -------------------------------------------------
        elif parts[0] == "BEGIN" and len(parts) == 2:
            pass
        elif parts[0] == "COMMIT" and len(parts) == 2:
            pass
        elif parts[0] == "ABORT" and len(parts) == 2:
            pass
        
        #Hashes -------------------------------------------------
        elif parts[0] == "HSET" and len(parts) == 2:
            pass
        elif parts[0] == "HGET" and len(parts) == 2:
            pass
        elif parts[0] == "HGETALL" and len(parts) == 2:
            pass
        
        #Lists -------------------------------------------------
        elif parts[0] == "LPUSH" and len(parts) == 2:
            pass
        elif parts[0] == "RPUSH" and len(parts) == 2:
            pass
        elif parts[0] == "LRANGE" and len(parts) == 2:
            pass
        
        #Counters -------------------------------------------------
        elif parts[0] == "INCR" and len(parts) == 2:
            pass
        elif parts[0] == "DECR" and len(parts) == 2:
            pass
        
        #Management -------------------------------------------------
        elif parts[0] == "FLUSHDB" and len(parts) == 2:
            pass
        
        #Error -------------------------------------------------
        else:
            print("Wrong Command. \"EXIT\" to quit")
            continue
        
if __name__ == "__main__":
    main()
#ak2555 Andrew Kim
# Main is main. Dunno how else to explain it.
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
        
        # SET FUNCTION
        if parts[0] == "SET" and len(parts) == 3:
            db.set(parts[1], parts[2])
            print("OK")
            continue
        
        # GET FUNCTION
        elif parts[0] == "GET" and len(parts) == 2:
            check = db.get(parts[1])
            if check == None:
                pass
            else:
                print(check)
            continue
        
        # EXIT FUNCTION
        elif parts[0] == "EXIT" and len(parts) == 1:
            break
        
        #Deletion & Existence -------------------------------------------------
        
        # DEL FUNCTION
        elif parts[0] == "DEL" and len(parts) == 2:
            print(db.delete(parts[1]))
            continue
        
        #EXISTS FUNCTION
        elif parts[0] == "EXISTS" and len(parts) == 2:
            print(db.exists(parts[1]))
            continue
        
        #Multi-ops -------------------------------------------------
        # so there should be either 3 or 5 or 7 or in that order so 1 + 2x = length
        # should also be key value pairs
        # MSET FUNCTION
        elif parts[0] == "MSET" and len(parts) >= 3 and len(parts) %2 == 1:
            db.mset(parts[1:]) 
            print("OK")
            continue
        
        # MGET FUNCTION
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
        #EXPIRE FUNCTION
        #change to int and set expiration on key
        elif parts[0] == "EXPIRE" and len(parts) == 3:
            try:
                seconds = int(parts[2])
            except ValueError:
                print("Error")
                continue
            print(db.expire(parts[1], seconds))
            continue
        
        #TTL FUNCTION
        #prints time left till expiration for key
        elif parts[0] == "TTL" and len(parts) == 2:
            print(db.ttl(parts[1]))
            continue
        
        #Range queries -------------------------------------------------
        #RANGE FUNCTION
        elif parts[0] == "RANGE" and len(parts) == 3:
            # only print the stuff thats in range and then print END
            keys = db.range(parts[1], parts[2])
            for k in keys:
                print(k)
            print("END")
            continue
        
        #Transactions -------------------------------------------------
        #BEGIN FUNCTION
        elif parts[0] == "BEGIN" and len(parts) == 1:
            if db.begin():
                print("OK")
            else:
                print("ERROR")
            continue
        
        #COMMIT FUNCTION
        elif parts[0] == "COMMIT" and len(parts) == 1:
            if db.commit():
                print("OK",)
            else:
                print("ERROR")
            continue
        
        #ABORT FUNCTION
        elif parts[0] == "ABORT" and len(parts) == 1:
            if db.abort():
                print("OK")
            else:
                print("ERROR")
            continue
        
        #Hashes ------------------------------------------------- UNFINISHED
        elif parts[0] == "HSET" and len(parts) == 2:
            pass
        elif parts[0] == "HGET" and len(parts) == 2:
            pass
        elif parts[0] == "HGETALL" and len(parts) == 2:
            pass
        
        #Lists -------------------------------------------------UNFINISHED
        elif parts[0] == "LPUSH" and len(parts) == 2:
            pass
        elif parts[0] == "RPUSH" and len(parts) == 2:
            pass
        elif parts[0] == "LRANGE" and len(parts) == 2:
            pass
        
        #Counters -------------------------------------------------UNFINISHED
        elif parts[0] == "INCR" and len(parts) == 2:
            pass
        elif parts[0] == "DECR" and len(parts) == 2:
            pass
        
        #Management ------------------------------------------------- UNFINISHED
        elif parts[0] == "FLUSHDB" and len(parts) == 2:
            pass
        
        #Error -------------------------------------------------
        else:
            print("Wrong Command. \"EXIT\" to quit")
            continue
        
if __name__ == "__main__":
    main()
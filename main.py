#ak2555 Andrew Kim
from database import Database


def main():
    #create database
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
        
        
        #Basic
        if parts[0] == "SET" and len(parts) == 3:
            db.set(parts[1], parts[2])
            print("SET command with " + parts[1] + " and " + parts[2])
            continue
        
        elif parts[0] == "GET" and len(parts) == 2:
            check = db.get(parts[1])
            if check == None:
                print("GET command got NULL")
            else:
                print("GET command gives " + check)
            continue
        
        elif parts[0] == "EXIT" and len(parts) == 1:
            break
        
        #Deletion & Existence
        elif parts[0] == "DEL" and len(parts) == 2:
            continue
        elif parts[0] == "EXISTS" and len(parts) == 2:
            continue
        
        #Multi-ops
        elif parts[0] == "MSET" and len(parts) == 2:
            continue
        elif parts[0] == "MGET" and len(parts) == 2:
            continue
        
        #Expiration
        elif parts[0] == "EXPIRE" and len(parts) == 2:
            continue
        elif parts[0] == "TTL" and len(parts) == 2:
            continue
        
        #Range queries
        elif parts[0] == "RANGE" and len(parts) == 2:
            continue
        
        #Transactions
        elif parts[0] == "BEGIN" and len(parts) == 2:
            continue
        elif parts[0] == "COMMIT" and len(parts) == 2:
            continue
        elif parts[0] == "ABORT" and len(parts) == 2:
            continue
        
        #Hashes
        elif parts[0] == "HSET" and len(parts) == 2:
            continue
        elif parts[0] == "HGET" and len(parts) == 2:
            continue
        elif parts[0] == "HGETALL" and len(parts) == 2:
            continue
        
        #Lists
        elif parts[0] == "LPUSH" and len(parts) == 2:
            continue
        elif parts[0] == "RPUSH" and len(parts) == 2:
            continue
        elif parts[0] == "LRANGE" and len(parts) == 2:
            continue
        
        #Counters
        elif parts[0] == "INCR" and len(parts) == 2:
            continue
        elif parts[0] == "DECR" and len(parts) == 2:
            continue
        
        #Management
        elif parts[0] == "FLUSHDB" and len(parts) == 2:
            continue
        
        #Error
        else:
            print("Wrong Command. \"EXIT\" to quit")
            continue
        
if __name__ == "__main__":
    main()
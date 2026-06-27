from db import insert_log
from db import get_all_logs 
import time 
import logging 
import threading 

logging.basicConfig(
    filename= "watcher.log" , 
    level = logging.INFO , 
    format = "%(asctime)s - %(levelname)s - %(message)s"
)





def parse_line(line):
    parts = line.split()
    timestamp = parts[0] + " " + parts[1]
    level = parts[2]
    message = " ".join(parts[3 : ])
    return timestamp , level , message 


def get_last_position():
    try:
        with open("position.txt", "r") as f:
            content = f.read().strip()
            if content == "":
                return 0
            return int(content)
    except FileNotFoundError:
        return 0

def save_position(position):
    with open("position.txt", "w") as f:
        f.write(str(position))



def watch_log(filepath):
    with open (filepath , mode = "r" ) as file : 

        last_position = get_last_position()
        file.seek(last_position)

        while True : 
            line = file.readline()
            if line:
                row  = line.strip()
                timestamp , level , message  = parse_line(row)
                insert_log(timestamp , level , message)
                logging.info(f"Inserted: {level} - {message}")
                save_position(file.tell())


            else : 
                time.sleep(1)




if __name__ == "__main__":
    thread = threading.Thread(target= watch_log  , args = ("test.log", ))
    thread.daemon = True 
    thread.start()
    print("Watcher running in background...")
    print("Main program is free to do other things")
    time.sleep(5)
    print("Done")
    
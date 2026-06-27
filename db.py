import sqlite3 




def init_db():
    connection = sqlite3.connect("logs.db")
    cursor = connection.cursor()
    cursor.execute(
        """
        CREATE TABLE if not exists log_entries (
            id Integer Primary Key , 
            timestamp Text , 
            level Text ,
            message Text 

        ) 
        """
    ) 
    connection.commit()
    connection.close()




def insert_log(timestamp  , level , message ) : 
    connection = sqlite3.connect("logs.db")
    cursor = connection.cursor()
    cursor.execute(
        """
        insert into log_entries (timestamp  , level , message )
                values(?,?,? ) 

        """ , (timestamp , level , message )
    )
    connection.commit()
    connection.close()




def get_all_logs ():
    connection = sqlite3.connect("logs.db")
    cursor = connection.cursor()
    cursor.execute("select * from  log_entries ")
    rows = cursor.fetchall()
    connection.close()
    return rows 



init_db()
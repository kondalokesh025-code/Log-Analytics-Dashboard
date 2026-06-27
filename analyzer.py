import numpy as np 





def count_by_level(logs):
    levels = np.array([row[2] for row in logs])
    unique,counts = np.unique (levels , return_counts=True )
    results = {str(l) : int(k) for l , k in zip(unique, counts)} 
    return results 


def error_rate(logs):
    if  (len(logs ) == 0 ):

        return 0.0 
    levels = np.array([row[2] for row in logs ])
    error_count = np.sum(levels == "ERROR")
    total = len(levels)
    return round((error_count/total)* 100 , 2 )

    

if __name__ == "__main__":
    fake_logs = [
        (1, "2024-01-01 10:00:00", "INFO",    "server started"),
        (2, "2024-01-01 10:05:00", "ERROR",   "connection failed"),
        (3, "2024-01-01 10:07:00", "WARNING", "high memory usage"),
        (4, "2024-01-01 10:09:00", "ERROR",   "timeout"),
        (5, "2024-01-01 10:11:00", "INFO",    "request received"),
        (6, "2024-01-01 10:15:00", "ERROR",   "disk full"),
    ]

    print(count_by_level(fake_logs))
    print(error_rate(fake_logs))
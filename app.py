from flask import Flask
from db import get_all_logs
from analyzer import count_by_level , error_rate
from log_watcher import watch_log
import threading 
from flask import jsonify
from flask import render_template 




app  = Flask(__name__)



@app.route("/")
def welcome():
    logs  = get_all_logs()
    return render_template("index.html" ,
                
                 total=len(logs),
        by_level=count_by_level(logs),
        error_rate=error_rate(logs),
        logs=logs

            )




@app.route("/api/stats")
def stats():
    logs = get_all_logs()
    return jsonify({
        "total_logs": len(logs),
        "by_level": count_by_level(logs),
        "error_rate": error_rate(logs)

    }
    )



    

if __name__== "__main__":
    try :


        thread = threading.Thread(target =watch_log , args=("test.log" , ))
        thread.daemon = True
        thread.start()
        print("Before app.run()")




        app.run(debug = True , use_reloader=False)
        print("After app.run()")
    except Exception as e :
        print(e)


   
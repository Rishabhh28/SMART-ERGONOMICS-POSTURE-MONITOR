import time
from datetime import datetime
from report_generator import saveSession, generateSessionGraphs

class SessionStats:
    def __init__(self):
        self.good_time = 0
        self.bad_time = 0
        self.alert_count = 0

        self.previous_time = time.time()

    def update(self, posture ):
        current_time = time.time()
        elapsed = current_time - self.previous_time
        self.previous_time = current_time
        if posture == "Good":
            self.good_time += elapsed
        else:
            self.bad_time += elapsed
    def addAlert(self):
        self.alert_count += 1

    def summary(self):
        total = (self.good_time + self.bad_time)

        if total == 0:
            return
        
        good_percentage = (self.good_time / total) * 100
        bad_percentage = (self.bad_time / total) * 100

        print("\n========== Session Summary ==========")
        print(f"Session Time      : {total:.1f} sec")
        print(f"Good Posture Time : {self.good_time:.1f} sec")
        print(f"Bad Posture Time  : {self.bad_time:.1f} sec")
        print(f"Good Percentage   : {(self.good_time / total) * 100:.1f}%")
        print(f"Bad Percentage    : {(self.bad_time / total) * 100:.1f}%")
        print(f"Alerts Triggered  : {self.alert_count}")
        print("====================================")
        
        
        session_data= {
            "Date": datetime.now().strftime("%Y-%m-%d"),
            "Time": datetime.now().strftime("%I:%M:%S %p"),
            "Session time (s)": round(total, 2),
            "Good Time (s)": round(self.good_time, 2),
            "Bad Time (s)": round(self.bad_time, 2),    
            "Good Percentage": round(good_percentage, 2),
            "Bad Percentage": round(bad_percentage, 2),
            "Alerts": self.alert_count
            
        }
        
        header = ["Date", "Time", "Session time (s)", "Good Time (s)", "Bad Time (s)", "Good Percentage", "Bad Percentage", "Alerts"]
        
        saveSession(session_data, header)
        generateSessionGraphs(session_data)
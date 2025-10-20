import customtkinter as ctk
import os
import glob
import time
import threading

# Simple Keylogger Detector (Current path only)
class FileMonitor:
    def __init__(self, show_alert):
        self.is_running = False
        self.show_alert = show_alert
        self.file_data = {}

    def start(self):
        self.is_running = True
        thread = threading.Thread(target=self.watch_files, daemon=True)
        thread.start()

    def stop(self):
        self.is_running = False

    def watch_files(self):
        while self.is_running:
            self.scan_text_files()
            time.sleep(5)

    def scan_text_files(self):
        current_path = os.getcwd()
        for file_path in glob.glob(os.path.join(current_path, "*.txt")):
            try:
                stats = os.stat(file_path)
                size = stats.st_size
                modified_time = stats.st_mtime

                if file_path not in self.file_data:
                    self.file_data[file_path] = (size, modified_time)
                else:
                    old_size, old_time = self.file_data[file_path]
                    if size != old_size or modified_time != old_time:
                        full_path = os.path.abspath(file_path)
                        self.show_alert(f"[ALERT] File modified: {full_path}")
                        self.file_data[file_path] = (size, modified_time)

            except FileNotFoundError:
                continue


# GUI
class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Simple Keylogger Detector")
        self.geometry("750x550")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        #File monitor instance
        self.monitor = FileMonitor(self.add_alert)

        #Main layout frame
        main_frame = ctk.CTkFrame(self, corner_radius=15)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        #Title
        self.title_label = ctk.CTkLabel(main_frame, text="Keylogger Detector", font=("Segoe UI", 24, "bold"))
        self.title_label.pack(pady=(10, 20))

        #Frame for start/stop buttons
        button_frame = ctk.CTkFrame(main_frame, corner_radius=10)
        button_frame.pack(pady=(0, 10))

        self.start_btn = ctk.CTkButton(
            button_frame, text="▶ Start Monitoring", width=180, height=40, command=self.start_monitor
        )
        self.start_btn.grid(row=0, column=0, padx=15, pady=10)

        self.stop_btn = ctk.CTkButton(
            button_frame, text="⏹ Stop Monitoring", width=180, height=40, command=self.stop_monitor
        )
        self.stop_btn.grid(row=0, column=1, padx=15, pady=10)

        #Status label
        self.status_label = ctk.CTkLabel(main_frame, text="Status: 💤 Idle", font=("Segoe UI", 14))
        self.status_label.pack(pady=(5, 10))

        #Alerts box
        self.alert_box = ctk.CTkTextbox(main_frame, width=700, height=300, font=("Consolas", 13))
        self.alert_box.pack(pady=(0, 15), fill="both", expand=True)

        #Clear alerts button
        self.clear_btn = ctk.CTkButton(main_frame, text="Clear Alerts", width=160, command=self.clear_alerts)
        self.clear_btn.pack(pady=(0, 10))

    def start_monitor(self):
        self.monitor.start()
        self.status_label.configure(text="Status: 🔍 Monitoring...")

    def stop_monitor(self):
        self.monitor.stop()
        self.status_label.configure(text="Status: 💤 Stopped")

    def add_alert(self, text):
        self.alert_box.insert("end", text + "\n")
        self.alert_box.see("end")

    def clear_alerts(self):
        self.alert_box.delete("1.0", "end")


#Run App
if __name__ == "__main__":
    app = App()
    app.mainloop()

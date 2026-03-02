
import os, subprocess, threading, sys, time
def run_cmd(cmd, cwd): subprocess.run(cmd, shell=True, cwd=cwd)
print("--- [STARTING Vocal Remover GOLD Development Mode] ---")
print("1. Starting Backend Server...")
t1 = threading.Thread(target=run_cmd, args=("python main.py", "vocal_remover_backend"))
t1.start()
time.sleep(2)
print("2. Starting Frontend Server...")
t2 = threading.Thread(target=run_cmd, args=("npm install && npm run dev", "vocal_remover_frontend"))
t2.start()

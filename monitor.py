# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: monitor.py.py
# @Author: Test-hejunrong
# @Time: 2024/8/9 10:04

import subprocess
import time
import threading
import sys

stop_event = threading.Event()


def start_script(script_name):
    return subprocess.Popen(["python3", script_name])


def monitor_script(script_name):
    process = start_script(script_name)
    while not stop_event.is_set():
        time.sleep(5)
        if process.poll() is not None:
            print(f"{script_name} 进程中断, 正在重新启动...")
            process = start_script(script_name)
    process.terminate()
    print(f"{script_name} 进程已停止")


def user_input_monitor():
    while not stop_event.is_set():
        user_input = sys.stdin.read(1)
        if user_input == 'p':
            stop_event.set()
            break


if __name__ == "__main__":
    scripts_to_monitor = ["run_cases.py", "received_mqtt.py"]
    threads = []

    input_thread = threading.Thread(target=user_input_monitor)
    input_thread.start()

    try:
        for script in scripts_to_monitor:
            thread = threading.Thread(target=monitor_script, args=(script,))
            thread.start()
            threads.append(thread)

        for thread in threads:
            thread.join()
    except KeyboardInterrupt:
        stop_event.set()

    input_thread.join()
    print("监控已停止")

# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: manage_server.py
# @Author: Test-hejunrong
# @Time: 2024/8/21 14:42

import os
import datetime
import subprocess


class ManageDevices:
    def __init__(self):
        self.devices_info = []

    @staticmethod
    def restart_adb():
        subprocess.run(['adb', 'kill-server'])
        subprocess.run(['adb', 'start-server'])

    @staticmethod
    def get_connected_devices():
        result = subprocess.run(['adb', 'devices'], capture_output=True, text=True)
        devices = []
        for line in result.stdout.splitlines():
            if '\tdevice' in line:
                devices.append(line.split('\t')[0])
        return devices

    @staticmethod
    def get_device_version(device_id):
        result = subprocess.run(['adb', '-s', device_id, 'shell', 'getprop', 'ro.build.version.release'], capture_output=True, text=True)
        return result.stdout.strip()

    def get_devices_info(self):
        self.devices_info = []
        devices = self.get_connected_devices()
        for device in devices:
            version = self.get_device_version(device)
            self.devices_info.append({'device_id': device, 'version': version})
        if not self.devices_info:
            print("无设备连接, 请检查设备连接情况.")
            raise SystemExit
        else:
            print(f"设备信息: {self.devices_info}")
            return self.devices_info


class ManageAppiumServer:
    def __init__(self, appium_path):
        self.server_path = appium_path

    @staticmethod
    def start_appium_server(host='127.0.0.1', port=4723, devices_info=None):
        if devices_info is None:
            devices_info = []
        processes = []
        ports = []
        for i, device in enumerate(devices_info):
            port += i * 2
            ports.append(port)
            try:
                # appium日志配置
                base_dir = os.path.dirname(os.path.abspath(__file__))
                appium_logs_dir = os.path.join(base_dir, 'appium_logs')
                log_dir = os.path.join(appium_logs_dir, f".\\{port}\\{datetime.datetime.now().strftime('%Y-%m-%d')}")
                log_file = os.path.join(log_dir, f"{datetime.datetime.now().strftime('%H-%M-%S')}.log")

                # 确保日志目录存在
                os.makedirs(log_dir, exist_ok=True)

                bootstrap_port = str(port + 1)
                command = f"appium -a {host} -p {port} -bp {bootstrap_port} -g {log_file} --session-override --local-timezone --log-timestamp"
                device_id = device.get('device_id')
                if device_id:
                    command += f' --default-capabilities "{{\\"udid\\": \\"{device_id}\\"}}"'
                print(f"\nCommand: {command}")
                process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True)
                print(f"Appium Server started with PID: {process.pid}")
                processes.append(process)
            except Exception as e:
                print(f"Error: {e}")
        for process in processes:
            process.communicate()
        return ports

    @classmethod
    def stop_appium_server(cls, ports):
        for port in ports:
            try:
                # 获取指定端口的进程信息
                p = os.popen(f'netstat -ano | findstr {port}')
                p0 = p.read().strip()
                if p0 and 'LISTENING' in p0:
                    # 提取进程ID
                    pid = int(p0.split('LISTENING')[1].strip().split()[0])
                    # 终止进程
                    os.popen(f'taskkill /F /PID {pid}')
                    print(f'Appium Server on port {port} has been stopped.')
                else:
                    print(f'No Appium Server is running.')
            except Exception as e:
                print(f"Error stopping Appium Server on port {port}: {e}")


if __name__ == '__main__':
    # 获取设备信息
    md = ManageDevices()
    devices_info = md.get_devices_info()
    # 启动 Appium 服务器
    ports = ManageAppiumServer.start_appium_server(devices_info=devices_info)
    # 停止 Appium 服务器
    ManageAppiumServer.stop_appium_server(ports)

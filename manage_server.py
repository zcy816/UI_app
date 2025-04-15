# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: manage_server.py
# @Author: Test-hejunrong
# @Time: 2024/8/21 14:42

import os
import time
import socket
import platform
import datetime
import subprocess
import threading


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
        self.restart_adb()
        devices = self.get_connected_devices()
        for device in devices:
            version = self.get_device_version(device)
            self.devices_info.append({'device_id': device, 'version': version, 'status': 'free', 'port': None})
        if not self.devices_info:
            print("无设备连接, 请检查设备连接情况.")
            raise SystemExit
        else:
            print(f"设备信息: {self.devices_info}")
            return self.devices_info


class ManageAppiumServer:
    def __init__(self, appium_path):
        self.server_path = appium_path
        self.processes = []

    @staticmethod
    def is_port_free(port):
        system = platform.system()
        if system == 'Windows':
            result = os.popen(f'netstat -ano | findstr :{port}').read().strip()
        else:
            result = os.popen(f'lsof -i :{port}').read().strip()
        return not result

    def find_free_port(self, start_port):
        port = start_port
        max_attempts = 10
        attempts = 0
        while attempts < max_attempts:
            if self.is_port_free(port):
                return port
            port += 2
            attempts += 1
        return None

    @staticmethod
    def wait_for_service(host, port, timeout=30):
        start_time = time.time()
        while time.time() - start_time < timeout:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                try:
                    s.connect((host, port))
                    return True
                except:
                    time.sleep(1)
        return False

    def start_appium_server(self, host='127.0.0.1', start_port=4723, devices_info=None):
        if devices_info is None:
            raise ValueError("设备信息为空")

        used_ports = set()  # 记录已分配的端口

        def start_server_for_device(device):
            if device['status'] == 'free':
                # 动态查找空闲端口
                port = self.find_free_port(start_port)
                while port in used_ports:  # 确保端口未被使用
                    port = self.find_free_port(port + 2)
                if port is None:
                    print(f"设备 {device['device_id']} 未找到可用端口")
                    device['status'] = 'queued'
                    return
                used_ports.add(port)  # 记录已使用的端口
                device['port'] = port
                device['status'] = 'busy'

                # 动态生成 Appium 服务器地址
                appium_server_host = f'http://{host}:{port}/wd/hub'
                device['appium_server_host'] = appium_server_host  # 将地址存入设备信息
                print(f"设备 {device['device_id']} 的 Appium 服务器地址: {appium_server_host}")

                try:
                    # appium日志配置
                    base_dir = os.path.dirname(os.path.abspath(__file__))
                    appium_logs_dir = os.path.join(base_dir, 'appium_logs')
                    log_dir = os.path.join(appium_logs_dir, f"{port}", datetime.datetime.now().strftime('%Y-%m-%d'))
                    log_file = os.path.join(log_dir, f"{datetime.datetime.now().strftime('%H-%M-%S')}.log")
                    # 确保日志目录存在
                    os.makedirs(log_dir, exist_ok=True)
                    # 启动 Appium 服务
                    bootstrap_port = str(port + 1)
                    command = f"appium -a {host} -p {port} -bp {bootstrap_port} --session-override --local-timezone"
                    if device.get('device_id'):
                        command += f' --default-capabilities "{{\\"udid\\": \\"{device["device_id"]}\\"}}"'
                    process = threading.Thread(target=self.run_command, args=(command,))
                    process.start()
                    self.processes.append(process)
                    # 检查服务是否启动
                    if not self.wait_for_service(host, port, timeout=30):
                        print(f"设备 {device['device_id']} 的 Appium 服务启动失败")
                        device['status'] = 'free'
                    else:
                        print(f"设备 {device['device_id']} 的 Appium 服务启动成功")
                except Exception as e:
                    print(f"启动设备 {device['device_id']} 的 Appium 服务时出错: {e}")

        threads = []
        for device in devices_info:
            thread = threading.Thread(target=start_server_for_device, args=(device,))
            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

        return devices_info

    @staticmethod
    def run_command(command):
        subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True).communicate()

    @staticmethod
    def wait_for_release(port, timeout=30):
        start_time = time.time()
        while time.time() - start_time < timeout:
            system = platform.system()
            if system == 'Windows':
                result = os.popen(f'netstat -ano | findstr :{port}').read().strip()
                if not result:
                    return True
            else:
                result = os.popen(f'lsof -i :{port}').read().strip()
                if not result:
                    return True
            time.sleep(1)
        return False

    @staticmethod
    def stop_appium_server(devices_info, initial_wait_timeout=30, max_wait_time=300):
        for device in devices_info:
            if device['status'] == 'free' and device['port']:
                try:
                    system = platform.system()
                    if system == 'Windows':
                        # 检查端口是否被占用
                        result = os.popen(f'netstat -ano | findstr :{device["port"]}').read().strip()
                        if result:
                            # 提取进程ID
                            lines = result.splitlines()
                            if len(lines) > 0:
                                pid = int(lines[0].split()[-1])
                                # 终止进程
                                os.popen(f'taskkill /PID {pid} /F')
                                print(f'端口 {device["port"]} 上的 Appium 服务正在停止.')
                            else:
                                print(f'端口 {device["port"]} 上没有运行的 Appium 服务.')
                        else:
                            print(f'端口 {device["port"]} 未被占用，无需停止服务.')
                    else:
                        # 检查端口是否被占用
                        result = os.popen(f'lsof -i :{device["port"]}').read().strip()
                        if result:
                            # 提取进程ID
                            lines = result.splitlines()
                            if len(lines) > 1:
                                pid = int(lines[1].split()[1])
                                # 终止进程
                                os.popen(f'kill -9 {pid}')
                                print(f'端口 {device["port"]} 上的 Appium 服务正在停止.')
                            else:
                                print(f'端口 {device["port"]} 上没有运行的 Appium 服务.')
                        else:
                            print(f'端口 {device["port"]} 未被占用，无需停止服务.')

                    # 等待端口释放
                    current_wait_time = initial_wait_timeout
                    while current_wait_time <= max_wait_time:
                        if ManageAppiumServer.wait_for_release(device['port'], timeout=current_wait_time):
                            print(f"端口 {device['port']} 已成功释放。")
                            break
                        else:
                            print(f"端口 {device['port']} 在 {current_wait_time} 秒内未能释放，继续等待...")
                            current_wait_time += initial_wait_timeout  # 增加等待时间

                    if current_wait_time > max_wait_time:
                        print(f"端口 {device['port']} 在最大等待时间 {max_wait_time} 秒内仍未释放。")

                except Exception as e:
                    print(f"停止端口 {device['port']} 上的 Appium 服务时出错: {e}")


if __name__ == '__main__':
    # 获取设备信息
    md = ManageDevices()
    devices_info = md.get_devices_info()
    # 启动 Appium 服务器
    ms = ManageAppiumServer(appium_path='appium')
    devices_info = ms.start_appium_server(devices_info=devices_info)
    # 停止 Appium 服务器
    ms.stop_appium_server(devices_info)

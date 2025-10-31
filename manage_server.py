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
import multiprocessing

class ManageDevices:
    def __init__(self):
        self.devices_info = []

    @staticmethod
    def restart_adb():
        """
        重启 adb 服务，确保设备连接状态最新
        :return:
        """
        subprocess.run(['adb', 'kill-server'])
        subprocess.run(['adb', 'start-server'])

    @staticmethod
    def get_connected_udids():
        """
        获取已连接的设备列表
        :return:
        """
        result = subprocess.run(['adb', 'devices'], capture_output=True, text=True)
        udids = []
        for line in result.stdout.splitlines():
            if '\tdevice' in line:
                udids.append(line.split('\t')[0])
        return udids

    @staticmethod
    def get_device_version(udid):
        """
        获取设备系统版本号
        :param udid:
        :return:
        """
        result = subprocess.run(['adb', '-s', udid, 'shell', 'getprop', 'ro.build.version.release'], capture_output=True, text=True)
        return result.stdout.strip()

    def get_devices_info(self, start_port=4723):
        """
        获取所有设备信息并分配端口
        :param start_port: 起始端口号
        :return:
        """
        self.devices_info = []
        udids = self.get_connected_udids()
        ms = ManageAppiumServer(appium_path='appium')
        port = start_port
        for udid in udids:
            version = self.get_device_version(udid)
            free_port = ms.find_free_port(port)
            if free_port is None:
                print(f"未找到可用端口，设备 {udid} 跳过")
                continue
            self.devices_info.append({
                'udid': udid,
                'version': version,
                'port': free_port,
                'appium_server_host': f'http://127.0.0.1:{free_port}/wd/hub'
            })
            port = free_port + 2  # 避免端口冲突
        if not self.devices_info:
            print("无设备连接, 请检查设备连接情况.")
            raise SystemExit
        else:
            print(f"设备信息: {self.devices_info}")
            return self.devices_info

    def get_desired_caps(self, udid):
        version = self.get_device_version(udid)
        desired_caps = {
            "platformName": "Android",
            "appium:platformVersion": version,
            "appium:udid": udid,
            "appium:appPackage": "com.smwl.x7market",
            "appium:appActivity": "com.smwl.x7market.activity.SplashActivity",
            "appium:automationName": "UiAutomator2",
            "appium:newCommandTimeout": 300,
            "appium:noReset": True,
            "appium:resetKeyboard": True,
            "appium:unicodeKeyboard": True,
            "appium:skipServerInstallation": True,
            "appium:skipDeviceInitialization": True,
            "appium:enableMultiWindows": True
        }
        return desired_caps


class ManageAppiumServer:
    def __init__(self, appium_path):
        self.server_path = appium_path
        self.processes = []

    @staticmethod
    def is_port_free(port):
        """
        检查端口是否空闲
        :param port:
        :return:
        """
        system = platform.system()
        if system == 'Windows':
            result = os.popen(f'netstat -ano | findstr :{port}').read().strip()
        else:
            result = os.popen(f'lsof -i :{port}').read().strip()
        return not result

    def find_free_port(self, start_port):
        """
        查找可用端口，避免端口冲突
        :param start_port:
        :return:
        """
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
        """
        等待 Appium 服务启动并监听端口
        :param host:
        :param port:
        :param timeout:
        :return:
        """
        start_time = time.time()
        while time.time() - start_time < timeout:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                try:
                    s.connect((host, port))
                    return True
                except:
                    time.sleep(1)
        return False

    def start_appium_server(self, devices_info):
        """
        为每台设备启动 Appium 服务，自动分配端口并记录服务地址
        :param devices_info: 设备信息列表，每项为字典
        :return: 更新后的设备信息列表（包含端口和服务地址）
        """
        if devices_info is None:
            raise ValueError("设备信息为空")

        processes = []

        for device in devices_info:
            udid = device['udid']
            port = device['port']
            appium_server_host = device['appium_server_host']
            print(f"设备 {udid} 的 Appium 服务器地址: {appium_server_host}")

            try:
                # 日志目录和文件准备
                base_dir = os.path.dirname(os.path.abspath(__file__))
                appium_logs_dir = os.path.join(base_dir, 'appium_logs')
                log_dir = os.path.join(appium_logs_dir, f"{port}", datetime.datetime.now().strftime('%Y-%m-%d'))
                log_file = os.path.join(log_dir, f"{datetime.datetime.now().strftime('%H-%M-%S')}.log")
                os.makedirs(log_dir, exist_ok=True)
                bootstrap_port = str(port + 1)
                # 构造启动命令
                command = f"appium -a 127.0.0.1 -p {port} -bp {bootstrap_port} --session-override --local-timezone"
                if device.get('udid'):
                    command += f' --default-capabilities "{{\\"udid\\": \\"{udid}\\"}}"'
                command += f" > {log_file} 2>&1"  # 日志重定向到文件

                # 用多进程启动服务
                process = multiprocessing.Process(target=self.run_command, args=(command,))
                process.start()
                self.processes.append(process)
                processes.append(process)

                # 等待服务启动
                if not self.wait_for_service('127.0.0.1', port, timeout=30):
                    print(f"设备 {udid} 的 Appium 服务启动失败")
                else:
                    print(f"设备 {udid} 的 Appium 服务启动成功")
            except Exception as e:
                print(f"启动设备 {udid} 的 Appium 服务时出错: {e}")

        # 等待所有进程结束
        for process in processes:
            process.join()

        return devices_info

    @staticmethod
    def run_command(command):
        """
        运行命令
        :param command:
        :return:
        """
        subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True)

    @staticmethod
    def wait_for_release(port, timeout=30):
        """
        等待端口释放
        :param port:
        :param timeout:
        :return:
        """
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
        """
        停止所有设备上的 Appium 服务
        :param devices_info: 设备信息列表
        :param initial_wait_timeout: 初始等待端口释放时间（秒）
        :param max_wait_time: 最大等待端口释放时间（秒）
        """
        for device in devices_info:
            port = device.get('port')
            # 仅当端口被占用时才尝试停止服务
            if port and not ManageAppiumServer.is_port_free(port):
                try:
                    system = platform.system()
                    if system == 'Windows':
                        # 查询端口对应的进程ID
                        result = os.popen(f'netstat -ano | findstr :{port}').read().strip()
                        if result:
                            lines = result.splitlines()
                            if len(lines) > 0:
                                pid = int(lines[0].split()[-1])
                                # 强制终止进程
                                os.popen(f'taskkill /PID {pid} /F')
                                print(f'端口 {port} 上的 Appium 服务正在停止.')
                            else:
                                print(f'端口 {port} 上没有运行的 Appium 服务.')
                        else:
                            print(f'端口 {port} 未被占用，无需停止服务.')
                    else:
                        # 查询端口对应的进程ID
                        result = os.popen(f'lsof -i :{port}').read().strip()
                        if result:
                            lines = result.splitlines()
                            if len(lines) > 1:
                                pid = int(lines[1].split()[1])
                                # 强制终止进程
                                os.popen(f'kill -9 {pid}')
                                print(f'端口 {port} 上的 Appium 服务正在停止.')
                            else:
                                print(f'端口 {port} 上没有运行的 Appium 服务.')
                        else:
                            print(f'端口 {port} 未被占用，无需停止服务.')

                    # 循环等待端口释放，每次递增等待时间
                    current_wait_time = initial_wait_timeout
                    while current_wait_time <= max_wait_time:
                        if ManageAppiumServer.wait_for_release(port, timeout=current_wait_time):
                            print(f"端口 {port} 已成功释放。")
                            break
                        else:
                            print(f"端口 {port} 在 {current_wait_time} 秒内未能释放，继续等待...")
                            current_wait_time += initial_wait_timeout

                    if current_wait_time > max_wait_time:
                        print(f"端口 {port} 在最大等待时间 {max_wait_time} 秒内仍未释放。")

                except Exception as e:
                    print(f"停止端口 {port} 上的 Appium 服务时出错: {e}")


if __name__ == '__main__':
    # 获取设备信息
    md = ManageDevices()
    devices_info = md.get_devices_info()
    # 启动 Appium 服务器
    ms = ManageAppiumServer(appium_path='appium')
    devices_info = ms.start_appium_server(devices_info=devices_info)
    # 停止 Appium 服务器
    ms.stop_appium_server(devices_info)

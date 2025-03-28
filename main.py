# !/usr/bin/env python3.8
# encoding: utf-8
# @Software: PyCharm
# @File: main.py
# @Author: Test-hejunrong
# @Time: 2023/8/24 18:47

import os
import time
import subprocess
import webbrowser
from manage_server import ManageDevices, ManageAppiumServer

if __name__ == '__main__':
    # 获取设备信息
    md = ManageDevices()
    devices_info = md.get_devices_info()

    # 启动 Appium 服务器
    ms = ManageAppiumServer(appium_path='appium')
    devices_info = ms.start_appium_server(devices_info=devices_info)

    # 时间戳为文件夹命名
    name = time.strftime('%Y-%m-%d')
    reportName = time.strftime('%H-%M-%S')

    try:
        # 执行测试并生成 pytest-testreport 报告
        subprocess.run(f'pytest -vs --reportPath=./result/pytest-testreport --report={name}_{reportName}_report.html --title=APP自动化测试 --tester=hejunrong --desc=APP上线前必测 --template=1', shell=True)

        # # 执行测试并生成 pytest-html-reporter 报告
        # subprocess.run(f'pytest -vs --durations=0 --html-report=./result/pytest-html-reporter/{name}/{reportName}/report.html', shell=True)

        # 打开 pytest测试报告
        report_path = os.path.abspath(f'./result/pytest-testreport/{name}_{reportName}_report.html')
        webbrowser.open(report_path)

        # # 执行测试并生成allure的json文件
        # subprocess.run(f'pytest -vs --durations=0 --alluredir ./result/allure/{name}/{reportName}', shell=True)

        # # 生成allure-pytest测试报告
        # command = subprocess.run(f'allure generate ./result/allure/{name}/{reportName} -o ./result/report/{name}/{reportName}', shell=True)

        # # 异常截图
        # allure.attach(str(command), name="allure生成输出", attachment_type=allure.attachment_type.TEXT)
    finally:
        # 将设备状态从 busy 变为 free
        for device in devices_info:
            if device['status'] == 'busy':
                device['status'] = 'free'
                print('测试结束,设备状态已重置')
        # 停止 Appium 服务器
        ms.stop_appium_server(devices_info=devices_info)
        # 启动allure服务，并打开allure-pytest测试报告
        # subprocess.run(f'allure serve ./result/allure/{name}/{reportName}', shell=True)

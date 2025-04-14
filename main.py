# !/usr/bin/env python3.8
# encoding: utf-8
# @Software: PyCharm
# @File: main.py
# @Author: Test-hejunrong
# @Time: 2023/8/24 18:47

import os
import time
import subprocess
import platform
from manage_server import ManageDevices, ManageAppiumServer
from utilities.send_dingtalk import send_dingtalk_message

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
    report_dir = './result/pytest-testreport'
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)
    report_path = os.path.abspath(f'{report_dir}/{name}_{reportName}_report.html')

    try:
        # 执行测试并生成 pytest-testreport 报告
        subprocess.run(f'pytest -vs --reportPath=./result/pytest-testreport --report={name}_{reportName}_report.html --title=APP自动化测试 --tester=hejunrong --desc=APP上线前必测 --template=1', shell=True)

        # # 执行测试并生成 pytest-html-reporter 报告
        # subprocess.run(f'pytest -vs --durations=0 --html-report=./result/pytest-html-reporter/{name}/{reportName}/report.html', shell=True)

        # # 执行测试并生成allure的json文件
        # subprocess.run(f'pytest -vs --durations=0 --alluredir ./result/allure/{name}/{reportName}', shell=True)

        # # 生成allure-pytest测试报告
        # command = subprocess.run(f'allure generate ./result/allure/{name}/{reportName} -o ./result/report/{name}/{reportName}', shell=True)

        # # 异常截图
        # allure.attach(str(command), name="allure生成输出", attachment_type=allure.attachment_type.TEXT)

        # 打开 pytest测试报告
        print(f"报告路径: {report_path}")
        if os.path.exists(report_path):
            print("报告文件存在")
            try:
                if platform.system() == 'Windows':
                    os.startfile(report_path)
                else:
                    subprocess.run(['open', report_path], check=True)
            except Exception as e:
                print(f"无法使用浏览器打开报告: {e}")
        else:
            print("报告文件不存在")

        # 发送钉钉消息
        webhook = "https://oapi.dingtalk.com/robot/send?access_token=3e456043bf32bd17e6efa0137da7cadcb0fce850a021a9936f5bab8721cec738"
        secret = "SEC8bde4bba7265f3ea2cd28ca5d6478af66a485cb338fb85296b493ad742bcc20a"
        message = f"{name}/{reportName}/report.html"  # 构造消息内容
        at_mobiles = []  # 艾特的成员手机号列表
        is_at_all = False  # 是否艾特所有人
        response = send_dingtalk_message(webhook, secret, message, at_mobiles, is_at_all)
        print(response)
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

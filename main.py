# !/usr/bin/env python3.8
# encoding: utf-8
# @Software: PyCharm
# @File: main.py
# @Author: Test-hejunrong
# @Time: 2023/8/24 18:47

import os
import time
from concurrent.futures import ThreadPoolExecutor
from manage_server import ManageDevices, ManageAppiumServer
from utilities.send_dingtalk import send_dingtalk_message
from utilities.send_email import send_email_with_picture

def run_test(device, report_dir, name, report_name):
    """
    执行测试脚本并发送钉钉消息
    :param device: 设备信息
    :param report_dir: 报告目录
    :param name: 报告日期
    :param report_name: 报告时间
    """
    appium_server_host = device['appium_server_host']
    report_path = os.path.abspath(f'{report_dir}/{name}_{report_name}_{device["device_id"]}_report.html')
    command = (
        f'pytest -vs --appium-server-host={appium_server_host} '
        f'--reportPath={report_dir} --report={name}_{report_name}_{device["device_id"]}_report.html '
        f'--title=APP自动化测试 --tester=hejunrong --desc=安卓XXX/模拟器XXX --template=1'
    )
    try:
        print(f"设备 {device['device_id']} 执行命令: {command}")
        os.system(command)
        print(f"设备 {device['device_id']} 测试完成，报告路径: {report_path}")

        # 钉钉推送
        webhook = "https://market.x7sy.com/public/dingtalk/robotSend?accessToken=c485a7c946fbfaee301a20649afa3d4b"
        secret = "SEC34db9ceff547ffecaac664ca1ceb522a26af86d416f520434af438f3efdbf20f"
        html_path = f'AndroidXXX_SimulatorXXX/result/pytest-testreport/{name}_{report_name}_{device["device_id"]}_report.html'
        at_mobiles = []  # 艾特的成员手机号列表
        is_at_all = True  # 是否艾特所有人
        response = send_dingtalk_message(webhook, secret, html_path, at_mobiles, is_at_all)
        print(f"设备 {device['device_id']} 钉钉消息发送结果: {response}")

        # 邮箱推送
        screenshot_path = f'AndroidXXX_SimulatorXXX/result/pytest-testreport/{name}_{report_name}_{device["device_id"]}_screenshot.png'
        sender = 'hejunrong666@qq.com'  # 发件人邮箱
        code = 'hjaxsdckcmajbjae'   # 邮箱授权码
        receiver = ['heyu@shangminet.net'] # 收件人邮箱列表
        response = send_email_with_picture(report_path, screenshot_path, sender, code, receiver)
        print(f'设备 {device["device_id"]} 邮件发送结果: {response}')
    finally:
        # 重置设备状态
        device['status'] = 'free'
        print(f"设备 {device['device_id']} 测试结束, 状态已重置")

if __name__ == '__main__':
    # 获取设备信息
    md = ManageDevices()
    devices_info = md.get_devices_info()

    # 启动 Appium 服务器
    ms = ManageAppiumServer(appium_path='appium')
    devices_info = ms.start_appium_server(devices_info=devices_info)

    # 时间戳为文件夹命名
    name = time.strftime('%Y-%m-%d')
    report_name = time.strftime('%H-%M-%S')
    report_dir = './result/pytest-testreport'
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)

    try:
        # 使用线程池并发执行测试
        with ThreadPoolExecutor() as executor:
            futures = [
                executor.submit(run_test, device, report_dir, name, report_name)
                for device in devices_info if device['status'] == 'busy'
            ]
            # 等待所有任务完成
            for future in futures:
                future.result()
    finally:
        # 停止 Appium 服务器
        ms.stop_appium_server(devices_info=devices_info)

    # try:
    #     # 执行测试并生成 pytest-testreport 报告
    #     subprocess.run(f'pytest -vs --reportPath=./result/pytest-testreport --report={name}_{report_name}_report.html --title=APP自动化测试 --tester=hejunrong --desc=APP上线前必测 --template=1', shell=True)
    #
    #     # # 执行测试并生成 pytest-html-reporter 报告
    #     # subprocess.run(f'pytest -vs --durations=0 --html-report=./result/pytest-html-reporter/{name}/{report_name}/report.html', shell=True)
    #
    #     # # 执行测试并生成allure的json文件
    #     # subprocess.run(f'pytest -vs --durations=0 --alluredir ./result/allure/{name}/{report_name}', shell=True)
    #
    #     # # 生成allure-pytest测试报告
    #     # command = subprocess.run(f'allure generate ./result/allure/{name}/{report_name} -o ./result/report/{name}/{report_name}', shell=True)
    #
    #     # # 异常截图
    #     # allure.attach(str(command), name="allure生成输出", attachment_type=allure.attachment_type.TEXT)
    #
    #     # # 打开 pytest测试报告
    #     # print(f"报告路径: {report_path}")
    #     # if os.path.exists(report_path):
    #     #     print("报告文件存在")
    #     #     try:
    #     #         if platform.system() == 'Windows':
    #     #             os.startfile(report_path)
    #     #         else:
    #     #             subprocess.run(['open', report_path], check=True)
    #     #     except Exception as e:
    #     #         print(f"无法使用浏览器打开报告: {e}")
    #     # else:
    #     #     print("报告文件不存在")
    #
    #     # 发送钉钉消息
    #     webhook = "https://market.x7sy.com/public/dingtalk/robotSend?accessToken=c485a7c946fbfaee301a20649afa3d4b"
    #     secret = "SEC34db9ceff547ffecaac664ca1ceb522a26af86d416f520434af438f3efdbf20f"
    #     message = f"xxx/result/pytest-testreport/{name}_{report_name}_report.html"  # 构造消息内容
    #     at_mobiles = []  # 艾特的成员手机号列表
    #     is_at_all = False  # 是否艾特所有人
    #     response = send_dingtalk_message(webhook, secret, message, at_mobiles, is_at_all)
    #     print(response)
    # finally:
    #     # 将设备状态从 busy 变为 free
    #     for device in devices_info:
    #         if device['status'] == 'busy':
    #             device['status'] = 'free'
    #             print('测试结束,设备状态已重置')
    #     # 停止 Appium 服务器
    #     ms.stop_appium_server(devices_info=devices_info)
    #     # 启动allure服务，并打开allure-pytest测试报告
    #     # subprocess.run(f'allure serve ./result/allure/{name}/{report_name}', shell=True)

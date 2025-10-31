# !/usr/bin/env python3.8
# encoding: utf-8
# @Software: PyCharm
# @File: main.py
# @Author: Test-hejunrong
# @Time: 2023/8/24 18:47

import os
import time
import datetime
from concurrent.futures import ProcessPoolExecutor
from manage_server import ManageDevices, ManageAppiumServer
from uti_lib.send_dingtalk import send_dingtalk_message
from uti_lib.send_email import send_email_with_picture

def send_report(device, report_path, name, report_name, report_dir, version):
    """
    发送测试报告（钉钉和邮箱）
    :param device:
    :param report_path:
    :param name:
    :param report_name:
    :param report_dir:
    :param version:
    :return:
    """
    # 钉钉推送
    webhook = "https://market.x7sy.com/public/dingtalk/robotSend?accessToken=c485a7c946fbfaee301a20649afa3d4b"
    secret = "SEC34db9ceff547ffecaac664ca1ceb522a26af86d416f520434af438f3efdbf20f"
    at_mobiles = []
    is_at_all = True
    udid = device['udid']
    html_path = os.path.relpath(report_path, start=os.path.dirname(os.getcwd()))
    dingtalk_response = send_dingtalk_message(webhook, secret, udid, version, html_path, at_mobiles, is_at_all)
    print(f"设备 {udid} 钉钉消息发送结果: {dingtalk_response}")

    # 邮箱推送
    current_time = datetime.datetime.now().time()
    if current_time >= datetime.time(20, 0):
        screenshot_path = os.path.abspath(f'{report_dir}/{name}_{report_name}_{udid}_screenshot.png')
        sender = 'hejunrong666@qq.com'
        code = 'qymktltbjnfdbhae'
        receiver = ['zhoucaiyun@shangminet.net', 'hejunrong@shangminet.net', 'heyu@shangminet.net']
        email_response = send_email_with_picture(report_path, screenshot_path, sender, code, receiver)
        print(f'设备 {udid} 邮件发送结果: {email_response}')
    else:
        print("当前时间未到20:00，不发送邮件。")

def run_test(device, report_dir, name, report_name):
    """
    执行测试并生成测试报告
    :param device:
    :param report_dir:
    :param name:
    :param report_name:
    :return:
    """
    version = device['version']
    appium_server_host = device['appium_server_host']
    udid = device['udid']
    report_path = os.path.abspath(f'{report_dir}/{name}_{report_name}_{udid.replace(":", "_")}_report.html')
    command = (
        f'pytest -vs --appium-server-host={appium_server_host} '
        f'--udid={udid} '
        f'--reportPath={report_dir} --report={name}_{report_name}_{udid.replace(":", "_")}_report.html '
        f'--title=APP自动化测试 --tester=hejunrong --desc="{udid}(安卓{version})" --template=1'
    )
    print(f"设备 {udid} 执行命令: {command}")
    os.system(command)
    print(f"设备 {udid} 测试完成，报告路径: {report_path}")

    # 发送测试报告
    # send_report(device, report_path, name, report_name, report_dir, version)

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
        # 多进程并发执行多设备测试
        with ProcessPoolExecutor() as executor:
            futures = [
                executor.submit(run_test, device.copy(), report_dir, name, report_name)
                for device in devices_info
            ]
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
    # finally:
    #     # 停止 Appium 服务器
    #     ms.stop_appium_server(devices_info=devices_info)
    #     # 启动allure服务，并打开allure-pytest测试报告
    #     # subprocess.run(f'allure serve ./result/allure/{name}/{report_name}', shell=True)

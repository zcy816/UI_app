# !/usr/bin/env python3.8
# encoding: utf-8
# @Software: PyCharm
# @File: main.py
# @Author: Test-hejunrong
# @Time: 2023/8/24 18:47

import os
import time
import allure


if __name__ == '__main__':
    # 时间戳为文件夹命名
    name = time.strftime('%Y-%m-%d')
    reportName = time.strftime('%H-%M-%S')
    # 执行测试并生成allure的json文件
    os.system('pytest -vs --durations=0 --alluredir ./result/allure/{}/{}'.format(name, reportName))
    # 生成测试报告
    command = os.system('allure generate ./result/allure/{}/{} -o ./result/report/{}/{}'.format(name, reportName, name, reportName))
    # 异常截图
    allure.attach(command, name="allure生成输出", attachment_type=allure.attachment_type.TEXT)
    # 打开测试报告
    os.system('allure open -h 127.0.0.1 -p 8888 ./result/report/{}/{}'.format(name, reportName))

    # pytest.main([
    #         '--report=_reports',
    #         '--title=小7手游测试报告',
    #         '--tester=测试人',
    #         '--desc=报告描述信息',
    #         '--template=1'])

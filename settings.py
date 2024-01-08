# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/6 17:03
# Author:xiaobin
# File:settings.py
# Software:PyCharm
import datetime
import os
import datetime

# 项目根目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 测试数据路径
TEST_DATA_FILE = os.path.join(BASE_DIR, 'test_data', 'cases.xlsx')
# 测试用例路径
TESTCASE_DIR = os.path.join(BASE_DIR, 'testcases')

# 日志配置
LOG_CONFIG = {
    'name': 'UI 自动化',
    'filename': os.path.join(BASE_DIR, 'logs', '{}.log'.format(datetime.datetime.now().strftime("%Y-%m-%d"))),
    'encoding': 'utf-8',
    'debug': True
}

# 全局默认等待时间
DEFAULT_TIMEOUT = 3

# 错误截图目录
ERROR_SCREENSHOT_DIR = os.path.join(BASE_DIR, 'screenshots')

# APP相关配置
APPIUM_SERVER_HOST = 'http://127.0.0.1:4723/wd/hub'

# desired caps
DESIRED_CAPS = {
    "platformName": "Android",
    "deviceName": "emulator-5560",
    "appPackage": "com.smwl.x7market",
    "appActivity": "com.smwl.x7market.activity.MainActivity",
    'noReset': True
}

# 测试报告
REPORT_CONFIG = {
    'filename': 'UI 自动化测试报告.html',
    'report_dir': os.path.join(BASE_DIR, 'reports'),
    'title': '自动化测试报告',
    'tester': '测试人',
    'desc': '小7手游'
}





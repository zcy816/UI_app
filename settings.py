# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/6 17:03
# Author:xiaobin
# File:settings.py
# Software:PyCharm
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
<<<<<<< HEAD
    "platformVersion" : "11",
    # "platformVersion": "5.1.1",
    # "platformVersion": "10",
    "deviceName": "172QHFZH2222",
    # "deviceName": "5596f2",
=======
    # "platformVersion" : "12",
    # "platformVersion" : "11",
    # "platformVersion": "9",
    "platformVersion": "10",
    # "deviceName": "172QHFZH2222",
    "deviceName": "5596f2",
>>>>>>> 9b012f39d9f8c52856d5956b5a46fb79e532ad2a
    # "deviceName": "emulator-5554",
    # "deviceName": "127.0.0.1:16384",
    # "deviceName": "79URX19327008558",
    "appPackage": "com.smwl.x7market",
    "appActivity": "com.smwl.x7market.activity.MainActivity",
    "noReset": True,
    "resetKeyboard": True,
    "unieodeKeyboard": True,
    "automationName": "Uiautomator2"
}

# test user
TEST_USER = {
    'username': '19924630016',
    'password': '123456'
}
TEST_USER2 = {
    'username': '19830933017',
    'password': '123456'
}
# test phone
TEST_PHONE = {
    'phone': '15307565939'
}
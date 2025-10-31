# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/6 17:03
# Author:Test-hejunrong
# File:settings.py
# Software:PyCharm
import os
import datetime

# 项目根目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# app安装包目录
APK_DIR = os.path.join(BASE_DIR, 'apk')
# 测试数据路径
TEST_DATA_FILE = os.path.join(BASE_DIR, 'test_data', 'cases.xlsx')
# 测试用例路径
TESTCASE_DIR = os.path.join(BASE_DIR, 'testcases')

# 日志配置
LOG_DATE = datetime.datetime.now().strftime("%Y-%m-%d")
LOG_TIME = datetime.datetime.now().strftime("%H-%M-%S")

# 日志目录
LOG_DIR = os.path.join(BASE_DIR, 'logs', LOG_DATE)
LOG_FILE = os.path.join(LOG_DIR, f"{LOG_TIME}.log")
# 确保日志目录存在
os.makedirs(LOG_DIR, exist_ok=True)

LOG_CONFIG = {
    'name': 'UI 自动化',
    'filename': LOG_FILE,
    'encoding': 'utf-8',
    'debug': True
}

# 全局默认等待时间
DEFAULT_TIMEOUT = 3

# 错误截图目录
ERROR_SCREENSHOT_DIR = os.path.join(BASE_DIR, 'screenshots', LOG_DATE)
# 确保截图目录存在
os.makedirs(ERROR_SCREENSHOT_DIR, exist_ok=True)

# test user
TEST_USER = {
    'username': 'oft326510',
    'password': '123456'
}
TEST_USER2 = {
    'username': 'amu629434',
    'password': '123456'
}

# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/24 18:47
# Author:xiaobin
# File:main.py
# Software:PyCharm
import subprocess

import pytest
import settings
import os
import time

from common.tools import get_opts

'''
在pytest命令中使用 ‘-m’ 参数来选择指定的标记运行

pytest -m success # 表示只执行success 标记的用例
可以多个标记一起使用and or 进行组合，注意需要使用双引号括起来
pytest -m "mark1 and mark2" # 表示只执行同时被mark1 和 mark2 标记的用例
pytest -m "mark1 or mark2" # 表示只执行mark1 或mark2标记的用例
'''
if __name__ == '__main__':
    # 时间戳为文件夹命名
    name = time.strftime('%Y%m%d')
    reportName = time.strftime('%H%M%S')
    # 生成allure的json文件
    os.system('pytest -m success -s -q --alluredir  ./result/allure/{}/{}'.format(name, reportName))
    # 生成测试报告
    os.system('allure generate ./result/allure/{}/{} -o ./result/report/{}/{}'.format(
        name, reportName, name, reportName
    ))

'''
    args = ['-m success', '-s', '-q', '--alluredir=reports', '--clean-alluredir', settings.TESTCASE_DIR]
    # 获取是否携带了标记参数
    arg = get_opts('-m')
    if arg:
        args.insert(0, '-m {}'.format(arg))

    arg = get_opts('--browser')
    if arg:
        args.insert(0, '--browser={}'.format(arg))
    pytest.main(args)
'''

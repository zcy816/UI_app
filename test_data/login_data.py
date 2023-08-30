# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/16 18:00
# Author:xiaobin
# File:login_data.py
# Software:PyCharm
import pytest

fail_cases = [
    # 标记数据参数化
    pytest.param({
        'title': "用户名为空",
        'request_data': {'username': '', 'password': '123456'},
        'error_msg': '用户名或密码不能为空'
    }, marks=pytest.mark.pp
    ),
    {
        'title': "密码为空",
        'request_data': {'username': 'we123', 'password': ''},
        'error_msg': '用户名或密码不能为空'
    },
    {
        'title': "密码不正确",
        'request_data': {'username': 'we123', 'password': '111111'},
        'error_msg': '账号或密码错误'
    }
]


success_cases = [
    {
        'title': '登录成功',
        'request_data': {'username': 'we123', 'password': '123456'},
        'nick_name': '风吹过八千里'
    }
]


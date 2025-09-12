# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: send_dingtalk.py
# @Author: Test-hejunrong
# @Time: 2025/4/12 15:00

import hashlib
import hmac
import base64
import time
import requests
import json
import socket

def get_local_ip():
    """
    获取本地IP地址
    :return: 本地IP地址字符串
    """
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
        print(f'本地ip地址：{local_ip}')
        return local_ip
    except Exception as e:
        print(f"获取本地IP地址失败: {e}")
        return "127.0.0.1"  # 返回默认ip地址

def send_dingtalk_message(webhook, secret, model, version, path, at_mobiles=None, is_at_all=False):
    """
    发送消息到钉钉群聊机器人，并艾特指定成员
    :param webhook: 钉钉机器人的Webhook URL
    :param secret: 机器人的密钥（如果设置了加签）
    :param model: 安卓机型
    :param version: 安卓版本号
    :param path: 测试报告的路径
    :param at_mobiles: 要艾特的成员手机号列表
    :param is_at_all: 是否艾特所有人
    """
    if at_mobiles is None:
        at_mobiles = []
    timestamp = str(round(time.time() * 1000))
    secret_enc = secret.encode('utf-8')
    string_to_sign = '{}\n{}'.format(timestamp, secret)
    string_to_sign_enc = string_to_sign.encode('utf-8')
    hmac_code = hmac.new(secret_enc, string_to_sign_enc, digestmod=hashlib.sha256).digest()
    sign = base64.b64encode(hmac_code).decode('utf-8')

    webhook_url = f"{webhook}&timestamp={timestamp}&sign={sign}"
    server_ip = get_local_ip()

    headers = {'Content-Type': 'application/json;charset=utf-8'}
    data = {
        "msgtype": "markdown",
        "markdown": {
            "title": "APP国际版自动化测试报告",
            "text": f"### APP国际版自动化测试报告\n{model}(安卓{version})[点击查看报告](http://{server_ip}/auto/{path})"
        },
        "at": {
            "atMobiles": at_mobiles,
            "isAtAll": is_at_all
        }
    }

    response = requests.post(webhook_url, headers=headers, data=json.dumps(data))
    return response.text

if __name__ == '__main__':
    webhook = "https://oapi.dingtalk.com/robot/send?access_token=3e456043bf32bd17e6efa0137da7cadcb0fce850a021a9936f5bab8721cec738"
    secret = "SEC8bde4bba7265f3ea2cd28ca5d6478af66a485cb338fb85296b493ad742bcc20a"

    path = f"2025-04-11_10-34-41_report.html"  # 测试报告路径
    at_mobiles = [18523055047]  # 要艾特的成员手机号列表
    is_at_all = False  # 是否艾特所有人

    print(send_dingtalk_message(webhook, secret, path, at_mobiles, is_at_all))

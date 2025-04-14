#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import hashlib
import hmac
import base64
import time
import requests
import json

def send_dingtalk_message(webhook, secret, message, at_mobiles=None, is_at_all=False):
    """
    发送消息到钉钉群聊机器人，并艾特指定成员
    :param webhook: 钉钉机器人的Webhook URL
    :param secret: 机器人的密钥（如果设置了加签）
    :param message: 要发送的消息文本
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

    headers = {'Content-Type': 'application/json;charset=utf-8'}
    data = {
        "msgtype": "text",
        "text": {
            "content": f"测试报告(安卓xxx)：http://192.168.12.200/auto/Androidxxx/result/pytest-testreport/{message}"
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

    message = f"2025-04-11_10-34-41_report.html"  # 要发送的消息内容
    at_mobiles = [18523055047]  # 要艾特的成员手机号列表
    is_at_all = False  # 是否艾特所有人

    print(send_dingtalk_message(webhook, secret, message, at_mobiles, is_at_all))

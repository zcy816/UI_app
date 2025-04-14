# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: send_email.py
# @Author: Test-hejunrong
# @Time: 2025/4/11 13:39

import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication

def send_email_with_html(report_path):
    """
    发送带有 HTML 报告的邮件，正文嵌入 HTML 内容，同时附加 HTML 文件作为附件
    """
    try:
        # 读取 HTML 文件内容
        with open(report_path, 'r', encoding='utf-8') as f:
            html_content = f.read()

        # 邮件配置
        sender = 'hejunrong666@qq.com'
        password = 'eumjgzevmeepbgig'  # 使用授权码
        receiver = ['hejunrong@shangminet.net']

        # 创建邮件对象
        msg = MIMEMultipart('alternative')
        msg['Subject'] = '自动化测试报告'
        msg['From'] = sender
        msg['To'] = ', '.join(receiver)

        # 添加 HTML 内容到正文
        msg.attach(MIMEText(html_content, 'html', 'utf-8'))

        # 添加 HTML 文件作为附件
        with open(report_path, 'rb') as f:
            html_part = MIMEApplication(f.read(), Name='test_report.html')
        html_part['Content-Disposition'] = 'attachment; filename="test_report.html"'
        msg.attach(html_part)

        # 发送邮件
        with smtplib.SMTP_SSL('smtp.qq.com', 465) as server:
            server.login(sender, password)
            server.sendmail(sender, receiver, msg.as_string())
            print("邮件发送成功！")
    except smtplib.SMTPAuthenticationError:
        print("SMTP认证失败，请检查邮箱账号和授权码是否正确。")
    except smtplib.SMTPException as e:
        print(f"SMTP错误：{e}")
    except Exception as e:
        print(f"其他错误：{e}")

if __name__ == '__main__':
    report_path = '../result/pytest-testreport/2025-04-10_16-48-15_report.html'
    send_email_with_html(report_path)
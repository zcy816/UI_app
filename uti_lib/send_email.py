# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: send_email.py
# @Author: Test-hejunrong
# @Time: 2025/4/11 13:39

import os
import time
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.application import MIMEApplication
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from settings import model

def send_email_with_html(report_path, sender, code, receiver):
    """
    发送带有HTML报告的邮件，正文嵌入HTML内容，同时附加HTML文件作为附件
    :param report_path: HTML报告文件路径
    :param sender: 发件人邮箱
    :param code: 发件人邮箱授权码
    :param receiver: 收件人邮箱列表
    """
    try:
        # 读取HTML文件内容
        with open(report_path, 'r', encoding='utf-8') as f:
            html_content = f.read()

        # 创建邮件对象
        msg = MIMEMultipart('alternative')
        msg['Subject'] = f'APP自动化测试报告({model})'
        msg['From'] = sender
        msg['To'] = ', '.join(receiver)

        # 添加HTML内容到正文
        msg.attach(MIMEText(html_content, 'html', 'utf-8'))

        # 添加HTML文件作为附件
        with open(report_path, 'rb') as f:
            html_part = MIMEApplication(f.read(), Name='test_report.html')
        html_part['Content-Disposition'] = 'attachment; filename="test_report.html"'
        msg.attach(html_part)

        # 发送邮件
        with smtplib.SMTP_SSL('smtp.qq.com', 465, timeout=30) as server:
            server.login(sender, code)
            server.sendmail(sender, receiver, msg.as_string())
            print("邮件发送成功！")
    except smtplib.SMTPAuthenticationError:
        print("SMTP认证失败，请检查邮箱账号和授权码是否正确。")
    except smtplib.SMTPException as e:
        print(f"SMTP错误：{e}")
    except Exception as e:
        print(f"其他错误：{e}")

def send_email_with_picture(html_path, screenshot_path, sender, code, receiver):
    """
    截取HTML页面生成完整图片，并发送邮件
    :param html_path: HTML文件路径
    :param screenshot_path: 截图保存路径
    :param sender: 发件人邮箱
    :param code: 发件人邮箱授权码
    :param receiver: 收件人邮箱列表
    """
    try:
        chrome_options = Options()
        chrome_options.add_argument('--headless')
        chrome_options.add_argument('--disable-gpu')
        chrome_options.add_argument('--no-sandbox')
        chrome_options.add_argument('--force-device-scale-factor=1')  # 防止DPI缩放导致截图模糊

        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        driver.get(f'file://{os.path.abspath(html_path)}')

        # 动态等待核心资源加载
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.TAG_NAME, 'body'))
        )

        # 动态计算页面总高度
        total_height = driver.execute_script(
            "return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight)"
        )
        # 滚动并触发懒加载
        current_position = 0
        scroll_step = 500  # 滚动步长
        while current_position < total_height:
            driver.execute_script(f"window.scrollTo(0, {current_position})")
            time.sleep(0.5)
            current_position += scroll_step
            # 动态更新页面高度
            new_height = driver.execute_script(
                "return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight)"
            )
            if new_height > total_height:
                total_height = new_height

        # 再次滚动到顶部，确保顶部内容被捕获
        driver.execute_script("window.scrollTo(0, 0)")

        # 最终窗口尺寸校准
        driver.set_window_size(
            driver.execute_script("return document.documentElement.clientWidth"),
            total_height
        )
        # 截图操作
        time.sleep(0.5)
        driver.save_screenshot(screenshot_path)
        driver.quit()

        # 创建邮件对象
        msg = MIMEMultipart('related')
        msg['Subject'] = 'APP自动化测试报告截图'
        msg['From'] = sender
        msg['To'] = ', '.join(receiver)

        # 添加图片到邮件附件
        with open(screenshot_path, 'rb') as f:
            img_data = f.read()
        img_part = MIMEApplication(img_data, Name='test_report.png')
        img_part['Content-Disposition'] = 'attachment; filename="test_report.png"'
        msg.attach(img_part)

        # 嵌入图片到正文
        html_content = f"""
            <html>
                <body>
                    <h3>自动化测试报告截图</h3>
                    <img src="cid:test_report" alt="测试报告截图">
                </body>
            </html>
            """
        msg.attach(MIMEText(html_content, 'html', 'utf-8'))

        # 嵌入图片
        from email.mime.image import MIMEImage
        with open(screenshot_path, 'rb') as f:
            img = MIMEImage(f.read())
            img.add_header('Content-ID', '<test_report>')
            msg.attach(img)

        # 发送邮件
        with smtplib.SMTP_SSL('smtp.qq.com', 465, timeout=30) as server:
            server.login(sender, code)
            server.sendmail(sender, receiver, msg.as_string())
            print("邮件发送成功！")
    except smtplib.SMTPAuthenticationError:
        print("SMTP认证失败，请检查邮箱账号和授权码是否正确。")
    except smtplib.SMTPException as e:
        print(f"SMTP错误：{e}")
    except Exception as e:
        print(f"其他错误：{e}")

if __name__ == '__main__':
    html_path = '../result/pytest-testreport/2025-04-10_16-48-15_report.html'
    screenshot_path = '../result/pytest-testreport/2025-04-10_16-48-15_screenshot.png'
    # 邮箱配置
    sender = 'hejunrong666@qq.com'  # 发件人邮箱
    code = 'hjaxsdckcmajbjae'  # 邮箱授权码
    receiver = ['heyu@shangminet.net']  # 收件人邮箱列表
    send_email_with_picture(html_path, screenshot_path, sender, code, receiver)

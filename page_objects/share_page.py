# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: share_page.py
# @Author:hejunrong
# @Time : 2023/11/22 15:30

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from page_objects.My_page import MyPage
from appium import webdriver


class SharePage(AppBasePage, BaseCase):
    name = '分享功能'

    # 分享链接
    share_link_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="分享链接"]')

    def share_link(self):
        """
        分享链接
        :return:
        toast:复制成功
        """
        self.wait_element_is_visible(self.share_link_loc, '分享链接').click()


if __name__ == '__main__':
    desird_caps = {
        "platformName": "Android",
        "deviceName": "5596f2",
        "appPackage": "com.smwl.x7market",
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        # 不清理缓存数据
        'noReset': True
    }

    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    page = MyPage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('我的')
    page.enter_invite_award_page()
    sp = SharePage(driver)
    sp.share_link()

# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: recovery_page.py
# @Author:hejunrong
# @Time : 2023/10/17 19:05

import time
from appium.webdriver.common.mobileby import MobileBy

import settings
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from page_objects.login_page import LoginPage

class RecoveryPage(AppBasePage):
    name = '回收页面'

    # 购买按钮
    emption_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/deal_home_purchase_layout')

    # 回收按钮
    recovery_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/deal_home_recycle_layout')

    # 出售按钮
    sell_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/deal_home_sell_layout')

    # 开局号按钮
    initaccount_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/deal_home_init_account_layout')

    # 记录按钮
    record_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/deal_home_record_layout')


    def enter_emption_page(self):
        """
        进入购买页面
        :return:
        """
        self.wait_element_is_visible(self.emption_btn_loc, '进入购买页面').click()

    def enter_recovery_page(self):
        """
        进入回收页面
        :return:
        """
        self.wait_element_is_visible(self.recovery_btn_loc, '进入回收页面').click()

    def enter_sell_page(self):
        """
        进入出售页面
        :return:
        """
        self.wait_element_is_visible(self.sell_btn_loc, '进入出售页面').click()

    def enter_init_account_page(self):
        """
        进入开局号页面
        :return:
        """
        self.wait_element_is_visible(self.initaccount_btn_loc, '进入开局号页面').click()

    def enter_record_page(self):
        """
        进入记录页面
        :return:
        """
        self.wait_element_is_visible(self.record_btn_loc, '进入记录页面').click()

if __name__ == '__main__':
    from appium import webdriver

    desird_caps = {
        "platformName": "Android",
        "platformVersion": "10",
        # "deviceName": "emulator-5560",
        "deviceName": "79URX19327008558",
        "appPackage": "com.smwl.x7market",
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        # 不清理缓存数据
        'noReset': True
        # 测试前后会卸载相关APP，必现搭配APP参数使用，否则会报错
        # 'fullReset': True,
        # 'app': 'D:../xx.apk'
    }
    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    page = RecoveryPage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('回收')
    page.enter_init_account_page()
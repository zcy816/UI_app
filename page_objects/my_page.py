# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/16 17:14
# Author:xiaobin
# File:my_page.py
# Software:PyCharm
import time

from appium.webdriver.common.mobileby import MobileBy

from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from common import logger


class MyPage(AppBasePage):
    name = '我的页面'
    # 进入登录页面的按钮
    login_page_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="未登录"]')

    # 进入设置页面的按钮
    settings_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/set_ll')

    # nickname 定位
    nick_name_loc = (MobileBy.ID, 'com.smwl.x7market:id/user_name_tv')

    # 退出登录按钮
    loginout_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="退出登录"]')
    # 确认退出登录
    confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    def enter_login_page(self):
        """
        进入登录页面
        :return:
        """
        self.wait_element_is_visible(self.login_page_loc, '进入登录页面').click()

    def enter_settings_page(self):
        """
        进入设置页面
        :return:
        """
        self.wait_element_is_visible(self.settings_btn_loc, '进入设置页面').click()

    def login_out(self):
        """
        退出登录
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="退出登录"]'):
                self.wait_element_is_visible(self.loginout_btn_loc, '退出登录').click()
                self.wait_element_is_visible(self.confirm_btn_loc, '确认退出按钮').click()
                self.logger.info('退出登录成功')
            else:
                self.logger.info('当前处于未登录状态')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def get_nick_name(self):
        """
        获取用户昵称
        :return:
        """
        return self.wait_element_is_visible(self.nick_name_loc, '获取用户昵称').get_text()


if __name__ == '__main__':
    from appium import webdriver

    desird_caps = {
        "platformName": "Android",
        "deviceName": "emulator-5560",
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
    page = MyPage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('我的')
    page.enter_settings_page()
    page.login_out()

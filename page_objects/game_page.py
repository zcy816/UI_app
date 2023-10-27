# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/13 10:23
# Author:xiaobin
# File:game_page.py
# Software:PyCharm

from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from appium.webdriver.common.mobileby import MobileBy
from page_objects.login_page import LoginPage
from page_objects.navigation_page import NavigationPage

class GamePage(AppBasePage, BaseCase):

    name = 'APP首页'

    # 小7月卡按钮
    monthcard_btn_loc = (MobileBy.XPATH, '//android.widget.RelativeLayout[1]/android.widget.LinearLayout[2]/android.widget.LinearLayout/android.view.ViewGroup[2]/android.widget.LinearLayout/android.widget.TextView[1]')
    # 右上角签到按钮
    sign_in_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/under_layer_iv')

    # 密码登录按钮
    login_tv = (MobileBy.XPATH,'//*[@text="密码登录"]')

    # 今日首发
    first_launch = (MobileBy.ID,'com.smwl.x7market:id/firstPublish_time_word')

    # 搜索游戏框
    search_game = (MobileBy.ID,'com.smwl.x7market:id/search_content')

    def enter_monthcard_page(self):
        """
        进入月卡页面
        :return:
        """
        self.wait_element_is_visible(self.monthcard_btn_loc,'小7月卡').click()

    def enter_signin_page(self):
        """
        进入签到
        :return:
        """
        self.wait_element_is_visible(self.sign_in_btn_loc, '签到').click()
        if self.wait(MobileBy.XPATH,'//*[@text="忘记密码"]'):
            LoginPage.login(self,'we123', '123456')
        elif self.wait(MobileBy.XPATH,'//*[@text="验证码登录"]'):
            self.wait_element_is_visible(self.login_tv,'密码登录')
            LoginPage.login(self, 'we123', '123456')
        else:
            pass

    def enter_firstlaunch_page(self):
        """
        点击今日首发游戏
        :return:
        """
        self.wait_element_is_visible(self.first_launch, '今日首发').click()

    def enter_searchgame_page(self):
        """
        点击搜素游戏
        :return:
        """
        self.wait_element_is_visible(self.search_game, '搜索游戏').click()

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
    page = GamePage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('游戏')
    page.enter_signin_page()
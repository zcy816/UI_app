# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/16 17:14
# Author:xiaobin
# File:my_page.py
# Software:PyCharm

import time
import settings
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from page_objects.login_page import LoginPage

class MyPage(AppBasePage):
    name = '我的页面'
    # 进入登录页面的按钮
    login_page_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="未登录"]')

    # 进入设置页面的按钮
    settings_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/set_ll')

    # nickname 定位
    nick_name_loc = (MobileBy.ID, 'com.smwl.x7market:id/user_name_tv')

    # 小7月卡按钮
    monthcard_btn_loc = (MobileBy.XPATH, '//*[@text="小7月卡"]')

    # 联系客服按钮
    service_btn_loc = (MobileBy.XPATH, '//*[@text="联系客服"]')

    # 关闭登陆弹窗
    close_login_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/login_close_iv')

    # 下载管理
    download_management_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/download_iv')

    # 我玩过的
    played_btn_loc = (MobileBy.XPATH, '//*[@text="我玩过的"]')

    # 预约的
    reservation_btn_loc = (MobileBy.XPATH, '//*[@text="预约的"]')
    def enter_login_page(self):
        """
        进入登录页面
        :return:
        """
        self.wait_element_is_visible(self.login_page_loc, '进入登录页面').click()

    def is_login(self):
        """
        判断登陆状态
        :return:
        """
        if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="未登录"]'):
            return True
        else:
            return False

    def enter_settings_page(self):
        """
        进入设置页面
        :return:
        """
        self.wait_element_is_visible(self.settings_btn_loc, '进入设置页面').click()



    def get_nick_name(self):
        """
        获取用户昵称
        :return:
        """
        return self.wait_element_is_visible(self.nick_name_loc, '获取用户昵称').get_text()


    def check_login(self):
        """
        检查是否有登录
        :return:
        """
        try:
            if self.get_nick_name() == '未登录':
                self.enter_login_page()
                lg = LoginPage()
                lg.login(**settings.TEST_USER)
            else:
                self.logger.info('当前用户已登录')
        except Exception as e:
            self.logger.error("登录出错")
            raise e

    def enter_monthcard_page(self):
        """
        进入月卡页面
        :return:
        """
        self.wait_element_is_visible(self.monthcard_btn_loc,'小7月卡').click()

    def enter_service_page(self):
        """
        进入联系客服页面
        :return:
        """
        self.wait_element_is_visible(self.service_btn_loc,'联系客服').click()
        if self.wait(MobileBy.XPATH,'//*[@text="密码登录"]'):
            self.wait_element_is_visible(self.close_login_btn_loc,'关闭登陆弹窗').click()
        else:
            pass

    def enter_download_page(self):
        """
        进入下载管理
        :return:
        """
        self.wait_element_is_visible(self.download_management_btn_loc,'下载管理').click()

    def click_played_page(self):
        """
        点击我玩过的
        :return:
        """
        self.wait_element_is_visible(self.played_btn_loc, '我玩过的').click()

    def click_reservation_page(self):
        """
        点击预约的
        :return:
        """
        self.wait_element_is_visible(self.reservation_btn_loc, '预约的').click()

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
    page = MyPage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('我的')
    # page.enter_monthcard_page()
    page.enter_service_page()
    # page.enter_settings_page()
    # page.login_out()

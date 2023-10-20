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

    # 右上角签到按钮
    sign_in_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/under_layer_iv')

    # 签到按钮
    sign_in_btn = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_tv')

    # 登录弹窗
    login_tv = (MobileBy.PARTIAL_LINK_TEXT, '登录')

    # 选择签到抽奖卡片
    draw_card = (MobileBy.ID, 'com.smwl.x7market:id/signature_reverse_cards_front_rl')

    # 抽奖结果
    result_card = (MobileBy.LINK_TEXT, '恭喜你获得')

    # 今日首发
    first_launch = (MobileBy.ID,'com.smwl.x7market:id/firstPublish_time_word')

    # 搜索游戏框
    search_game = (MobileBy.ID,'com.smwl.x7market:id/search_content')

    def sign_in(self):
        self.wait_element_is_visible(self.sign_in_btn_loc, '右上角签到按钮').click()
        try:
            self.wait_element_is_visible(self.sign_in_btn, '签到按钮').click()
            if '登录' in self.wait(self.login_tv, '登录弹窗文本'):
                LoginPage.login('we123', '123456')
                self.wait_element_is_visible(self.sign_in_btn, '签到按钮').click()
                self.wait_element_is_visible(self.draw_card, '卡片抽奖').click()

                if self.get_toast_msg() == '暂不支持使用模拟器进行签到哦~':
                    return '模拟器不支持签到'
                elif self.get_toast_msg() == '抱歉，您的小7账号已经签到过啦，请明天再来~':
                    return '今天已签到'
                elif self.wait(self.result_card, '签到奖励'):
                    return '签到成功'
                else:
                    self.get_page_screenshot()
                    self.logger.error('签到异常')
            else:
                if self.get_toast_msg() == '暂不支持使用模拟器进行签到哦~':
                    return '模拟器不支持签到'
                elif self.get_toast_msg() == '抱歉，您的小7账号已经签到过啦，请明天再来~':
                    return '今天已签到'
                elif self.wait(self.result_card, '签到奖励'):
                    return '签到成功'
                else:
                    self.get_page_screenshot()
                    self.logger.error('签到异常')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('签到操作异常')
            raise e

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
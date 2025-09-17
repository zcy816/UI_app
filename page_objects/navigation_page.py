# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/15 16:27
# Author:Test-hejunrong
# File:navigation_page.py
# Software:PyCharm

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class NavigationPage(AppBasePage, BaseCase):
    name = '导航栏'

    # 游戏按钮
    game_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("游戏")')

    # 首页分栏
    home_tab_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("首页")')

    # 群聊按钮
    im_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("群聊")')

    # 返回按钮
    back_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/search_back_iv')

    # 交易按钮
    trade_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("交易")')

    # 购买分栏
    buy_tab_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("购买").instance(0)')

    # 我的按钮
    my_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我的")')

    # 我玩过的分栏
    played_tab_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我玩过的")')

    # 我知道了
    know_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我知道了")')

    # 取消按钮
    cancel_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("取消")')

    def switch_navigation(self, nav_name):
        """
        切换到名字为nav_name的页面
        :param nav_name:
        :return:
        """
        if nav_name == '游戏':
            self.wait_element_is_visible(self.game_btn_loc, '导航到游戏').click()
            self.wait_element_is_visible(self.home_tab_loc, '首页分栏')
        elif nav_name == '群聊':
            self.wait_element_is_visible(self.im_btn_loc, '导航到群聊').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tip_pop_content_tv'):
                self.click_remind_text()
                self.wait_element_is_visible(self.back_btn_loc, '返回群聊列表').click()
        elif nav_name == '交易':
            self.wait_element_is_visible(self.trade_btn_loc, '导航到交易').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_basics_title_tv'):
                self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tip_pop_content_tv'):
                self.click_remind_text()
            self.wait_element_is_visible(self.buy_tab_loc, '购买分栏').click()
        elif nav_name == '我的':
            self.wait_element_is_visible(self.my_btn_loc, '导航到我的').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("云挂机闲置提醒")'):
                self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
            self.wait_element_is_visible(self.played_tab_loc, '我玩过的分栏').click()
        else:
            raise ValueError('没有这个菜单')
        self.swipe_by_direction('down', action='向下滑动', duration=1000, distance=500)
        self.delay(1)

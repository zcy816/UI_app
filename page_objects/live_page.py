# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: live_page.py
# @Author:hejunrong
# @Time : 2023/10/30 14:59

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class LivePage(AppBasePage, BaseCase):
    name = '直播页面'

    # 直播分栏画面
    live_frame_loc = (MobileBy.XPATH,'(//android.widget.TextView[@resource-id="com.smwl.x7market:id/living_tv"])[1]')

    # 搜索页icon
    search_live_icon = (MobileBy.ID,'com.smwl.x7market:id/icon_iv')

    # 详情页直播画面
    details_live_loc = (MobileBy.ID,'com.smwl.x7market:id/live_cover_iv')

    # 直播输入框
    live_input_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_tv')

    # 直播礼物
    live_gift_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_gift_iv')

    # 直播群聊
    live_group_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_group_iv')

    # 右上角设置按钮
    live_settings_loc = (MobileBy.ID,'com.smwl.x7market:id/x7_game_live_setting_iv')


    def enter_live(self):
        """
        直播分栏进入直播
        :return:
        """
        self.wait_element_is_visible(self.live_frame_loc,'点击直播画面').click()

    def search_live(self):
        """
        搜索进入直播
        :return:
        """
        self.wait_element_is_visible(self.search_live_icon,'搜索icon').click()

    def detail_live(self):
        """
        详情页进入直播
        :return:
        """
        self.wait_element_is_visible(self.details_live_loc,'详情页直播画面').click()

    def live_speak(self):
        """
        直播发言
        :return:
        """
        self.wait_element_is_visible(self.live_input_loc,'直播发言').click()


    def live_gift(self):
        """
        直播送礼
        :return:
        """
        self.wait_element_is_visible(self.live_gift_loc, '直播送礼').click()


    def live_group(self):
        """
        直播群聊
        :return:
        """
        self.wait_element_is_visible(self.live_group_loc,'直播群聊').click()


    def live_setting(self):
        """
        直播设置
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()

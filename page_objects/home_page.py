# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: home_page.py
# @Author:hejunrong
# @Time : 2023/11/2 15:35

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class HomePage(AppBasePage, BaseCase):
    name = '个人主页'


    # 玩过的
    played_columns_loc = (MobileBy.XPATH, '//*[@text="玩过的"]')

    # 发布的
    release_columns_loc = (MobileBy.XPATH, '//*[@text="发布的"]')

    # 点赞的
    like_columns_loc = (MobileBy.XPATH, '//*[@text="点赞的"]')

    # 回复的
    reply_columns_loc = (MobileBy.XPATH, '//*[@text="回复的"]')

    # 时长切换
    duration_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/user_center_duration_range_tv')

    # 发布的/点赞的/回复的 第一条帖子
    post1 = (MobileBy.XPATH,'(//android.widget.RelativeLayout[@resource-id="com.smwl.x7market:id/root_layout"])[1]')

    # 小7虎icon
    empty_icon = (MobileBy.ID,'com.smwl.x7market:id/common_no_data_bg_iv')



    def personal_played(self):
        """
        玩过的
        :return:
        """
        self.wait_element_is_visible(self.played_columns_loc,'玩过的').click()
        self.wait_element_is_visible(self.duration_btn_loc,'切换总时长').click()
        if self.wait(MobileBy.XPATH,'(//android.widget.RelativeLayout[@resource-id="com.smwl.x7market:id/root_layout"])[1]') or self.wait(MobileBy.ID,'com.smwl.x7market:id/common_no_data_bg_iv'):
            return True
        else:
            return False


    def personal_release(self):
        """
        发布的
        :return:
        """
        self.wait_element_is_visible(self.release_columns_loc,'发布的').click()
        if self.wait(MobileBy.XPATH,'(//android.widget.RelativeLayout[@resource-id="com.smwl.x7market:id/root_layout"])[1]') or self.wait(MobileBy.ID, 'com.smwl.x7market:id/common_no_data_bg_iv'):
            return True
        else:
            return False


    def personal_like(self):
        """
        点赞的
        :return:
        """
        self.wait_element_is_visible(self.like_columns_loc,'点赞的').click()
        if self.wait(MobileBy.XPATH,'(//android.widget.RelativeLayout[@resource-id="com.smwl.x7market:id/root_layout"])[1]') or self.wait(MobileBy.ID, 'com.smwl.x7market:id/common_no_data_bg_iv'):
            return True
        else:
            return False


    def personal_reply(self):
        """
        回复的
        :return:
        """
        self.wait_element_is_visible(self.reply_columns_loc,'回复的').click()
        if self.wait(MobileBy.XPATH,'(//android.widget.RelativeLayout[@resource-id="com.smwl.x7market:id/root_layout"])[1]') or self.wait(MobileBy.ID, 'com.smwl.x7market:id/common_no_data_bg_iv'):
            return True
        else:
            return False
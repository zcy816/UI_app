# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: personal_page.py
# @Author: Test-hejunrong
# @Time: 2023/11/2 15:35

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class PersonalPage(AppBasePage, BaseCase):
    name = '个人主页'

    # 玩过的
    played_columns_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("玩过的")')

    # 发布的
    release_columns_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("发布的")')

    # 点赞的
    like_columns_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("点赞的")')

    # 回复的
    reply_columns_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("回复的")')

    # 两周内
    two_weeks_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("两周内")')

    # 下载/安装/打开
    download_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/mine_download_helper_tv").instance(0)')

    # 个人主页
    personal_homepage = (MobileBy.ID, 'com.smwl.x7market:id/user_login_arrow_iv')

    # 社区
    community_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("社区999+")')

    def personal_played(self):
        """
        玩过的
        :return:
        """
        self.wait_element_is_visible(self.played_columns_loc, '玩过的').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("两周内")'):
            self.wait_element_is_visible(self.two_weeks_loc, '两周内').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/mine_download_helper_tv").instance(0)', 5):
            text = self.wait_element_is_visible(self.download_btn_loc, '下载').get_text()
            return text
        else:
            self.logger.info('没有下载按钮')
            return None

    def personal_release(self):
        """
        发布的
        :return:
        """
        self.wait_element_is_visible(self.release_columns_loc, '发布的').click()
        self.delay(1)

    def personal_like(self):
        """
        点赞的
        :return:
        """
        self.wait_element_is_visible(self.like_columns_loc, '点赞的').click()
        self.delay(1)

    def personal_reply(self):
        """
        回复的
        :return:
        """
        self.wait_element_is_visible(self.reply_columns_loc, '回复的').click()
        self.delay(1)

    def enter_community_page(self, game_name):
        """
        进入社区页
        :param game_name:
        :return:
        """
        self.wait_element_is_visible(self.release_columns_loc, '发布的').click()
        self.delay(1)
        action = f'进入[{game_name}]游戏详情页'
        loc = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}").instance(0)')
        self.swipe_to_capture_element(game_name)
        self.wait_element_is_visible(loc, action).click()
        self.wait_element_is_visible(self.community_loc, '进入社区').click()

    def check_content(self):
        """
        检查内容是否展示
        :return:
        """
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/root_layout").instance(0)') or self.wait(MobileBy.ID, 'com.smwl.x7market:id/common_no_data_bg_iv'):
            return True
        else:
            return False

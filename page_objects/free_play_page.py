# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: free_play_page.py
# @Author: Test-hejunrong
# @Time: 2025/2/20 18:29

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class FreePlayPage(AppBasePage, BaseCase):
    name = '放心玩功能'

    # 规则按钮
    rule_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("规则")')

    # 去玩游戏
    play_game_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("去玩游戏")')

    # 具体退还规则
    return_rule_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("退还规则")')

    # 返回按钮
    back_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("header_left_icon")')

    # 详情按钮
    details_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("详情")')

    def view_rule(self):
        """
        查看规则
        :return:
        """
        try:
            self.wait_element_is_visible(self.rule_btn_loc, '规则').click()
            text = self.wait_element_is_visible(self.return_rule_loc, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc, '返回').click()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('查看规则失败')
            raise e

    def go_to_play(self):
        try:
            self.wait_element_is_visible(self.play_game_loc, '去玩游戏').click()
            text = self.wait_element_is_visible(self.details_btn_loc, '详情').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('跳转游戏详情页失败')
            raise e

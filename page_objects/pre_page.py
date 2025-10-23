# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: pre_page.py
# @Author: Test-hejunrong
# @Time: 2025/10/22 17:00

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage

class PrePage(AppBasePage, BaseCase):
    name = '前置页面'

    # 隐私政策内容
    privacy_policy_content_loc = (MobileBy.ID, 'com.smwl.x7market:id/privacy_policy_bottom_content_tv')

    # 不同意按钮
    disagree_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/privacy_policy_disagree_tv')

    # 仅使用基本功能
    basic_functionality_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/complete_module_disagree_tv')

    # 排行榜第一游戏
    first_game_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("1")')

    # 下载按钮
    download_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("下载")')

    # 同意并切换完整模式
    complete_mode_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("同意并切换至完整模式")')

    def get_privacy_policy_content(self):
        """
        获取隐私政策内容
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/privacy_policy_bottom_content_tv', 10):
                self.logger.info('隐私政策内容已加载')
                text = self.wait_element_is_visible(self.privacy_policy_content_loc, '隐私政策内容').get_text()
                return text
            else:
                self.logger.info('隐私政策内容加载异常')
                return None
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('获取隐私政策内容失败: {}'.format(e))
            return None

    def enter_simplified_mode(self):
        """
        进入简易模式
        :return:
        """
        try:
            self.wait_element_is_visible(self.disagree_btn_loc, '不同意按钮').click()
            self.wait_element_is_visible(self.basic_functionality_btn_loc, '仅使用基本功能').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("切换完整功能模式")',10):
                text = '已进入简易模式'
                self.logger.info('已进入简易模式')
                return text
            else:
                self.get_page_screenshot()
                self.logger.info('简易模式进入异常')
                return None
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('进入简易模式失败: {}'.format(e))
            raise e

    def switch_complete_mode(self):
        """
        切换完整模式
        :return:
        """
        self.wait_element_is_visible(self.first_game_loc, '排行榜第一游戏').click()
        self.wait_element_is_visible(self.download_btn_loc, '下载').click()
        self.wait_element_is_visible(self.complete_mode_btn_loc, '切换完整模式').click()
        try:
            self.system_allow_permission()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tab_icon_iv',10):
                text = '切换完整模式成功'
                self.logger.info('已切换至完整模式')
                return text
            else:
                self.logger.info('完整模式切换异常')
                return None
        except Exception:
            self.get_page_screenshot()
            self.logger.error('切换完整模式失败')
            return None




# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: update_page.py
# @Author:hejunrong
# @Time : 2023/11/2 10:13

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class UpdatePage(AppBasePage, BaseCase):
    name = '更新功能'

    # 就不升级
    no_upgrade_loc = (MobileBy.ID,'com.smwl.x7market:id/cancel')

    # 检查更新
    check_update_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_setting_center_item_right_tv')

    # 立即安装
    install_now_loc = (MobileBy.ID,'com.smwl.x7market:id/install_now_tv')

    # 继续安装
    continue_install = (MobileBy.ID, 'com.huawei.appmarket:id/hidden_card_install_button_continue')

    # 打开APP
    open_btn_loc = (MobileBy.ID,'com.huawei.appmarket:id/hidden_card_install_completed_button_open')

    # 同意并进入
    agree_privacy = (MobileBy.ID,'com.smwl.x7market:id/privacy_policy_agree_tv')


    def vision_update(self):
        """
        首页版本更新
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH,'//android.widget.TextView[@text="发现新版本"]'):
                self.wait_element_is_visible(self.install_now_loc,'立即安装').click()
                self.wait_element_is_visible(self.continue_install, '继续安装').click()
                if self.wait(MobileBy.ID, 'com.huawei.appmarket:id/install_confirm_normal_loading_text'):
                    self.wait_element_is_visible(self.open_btn_loc, '打开APP').click()
                else:
                    self.get_page_screenshot()
                    self.logger.error('更新失败')
            else:
                self.get_page_screenshot()
                self.logger.error('已是最新版本')
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def function_update(self):
        """
        指定功能强更
        :return:
        """
        try:
            if self.wait(MobileBy.ID,'com.smwl.x7market:id/ok'):
                text = self.wait_element_is_visible(self.no_upgrade_loc,'获取控件文本').get_text()
                self.logger.info('功能强更正常')
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('功能强更异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def check_update(self):
        """
        检查更新并安装
        :return:
        """
        try:
            self.wait_element_is_visible(self.check_update_loc, '检查更新').click()
            text1 = self.wait_element_is_visible(self.check_update_loc,'获取按钮文本').get_text()
            if self.wait(MobileBy.XPATH,'//android.widget.TextView[@text="发现新版本"]'):
                self.wait_element_is_visible(self.install_now_loc,'立即安装').click()
                self.wait_element_is_visible(self.continue_install, '继续安装').click()
                if self.wait(MobileBy.ID,'com.huawei.appmarket:id/install_confirm_normal_loading_text'):
                    self.wait_element_is_visible(self.open_btn_loc,'打开APP').click()
                    return text1
                else:
                    self.get_page_screenshot()
                    self.logger.error('更新失败')
            else:
                self.get_page_screenshot()
                self.logger.error('已是最新版本')
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def privacy_policy(self):
        """
        隐私政策
        :return:
        """
        try:
            if self.wait(MobileBy.ID,'com.smwl.x7market:id/privacy_policy_top_content_tv') and self.wait(MobileBy.ID,'com.smwl.x7market:id/privacy_policy_bottom_content_tv') and self.wait(MobileBy.ID,'com.smwl.x7market:id/privacy_policy_end_content_tv'):
                self.wait_element_is_visible(self.agree_privacy,'同意并进入').click()
            else:
                self.get_page_screenshot()
                self.logger.error('隐私政策异常')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('APP启动失败')
            raise e


    def check_version(self):
        """
        更新后检查版本
        :return:
        """
        text2 = self.wait_element_is_visible(self.check_update_loc,'获取按钮文本').get_text()
        return text2
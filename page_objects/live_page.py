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

    # 直播画面框
    live_frame_loc = (MobileBy.ID,'com.smwl.x7market:id/live_display_cover_iv')
    # 直播输入框
    live_input_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_tv')
    # 直播礼物
    live_gift_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_gift_iv')
    # 直播群聊
    live_group_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_group_iv')
    # 右上角设置按钮
    live_settings_loc = (MobileBy.ID,'com.smwl.x7market:id/x7_game_live_setting_iv')

    # 立即认证
    authenticate_btn_loc = (MobileBy.XPATH, '//*[@text="立即认证"]')
    # 真实姓名
    realname_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[1]')
    # 身份证号码
    idcard_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[2]')
    # 确认提交按钮
    submission_btn_loc = (MobileBy.XPATH, '//*[@text="确认提交"]')
    # 认证成功title
    authentication_success = (MobileBy.XPATH, '//*[@text="恭喜你，验证成功"]')


    def enter_live(self):
        """
        进入直播
        :return:
        """
        self.wait_element_is_visible(self.live_frame_loc,'点击直播画面').click()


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


    def authentication(self):
        """
        实名认证
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn'):
                self.logger.info('实名认证弹窗正常')
                self.wait_element_is_visible(self.authenticate_btn_loc, '立即认证').click()
                if self.wait(MobileBy.XPATH, '//*[@text="根据国家相关法律，需要进行实名认证"]'):
                    self.wait_element_is_visible(self.realname_input_loc, '姓名').send_keys('陈铭')
                    self.wait_element_is_visible(self.idcard_input_loc, '身份证号码').send_keys('500104199807270010')
                    self.wait_element_is_visible(self.submission_btn_loc, '确认提交').click()
                    text = self.wait_element_is_visible(self.authentication_success, '获取文本信息').get_text()
                    return text
                else:
                    self.get_page_screenshot()
                    self.logger.error('实名认证页面异常')
            else:
                self.get_page_screenshot()
                self.logger.error('无需实名认证')
        except Exception as e:
            self.get_page_screenshot()
            raise e
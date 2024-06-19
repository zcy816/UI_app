# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: sign_page.py
# @Author: Test-hejunrong
# @Time: 2023/9/12 19:19

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class SignPage(AppBasePage, BaseCase):
    name = '签到功能'

    # 签到按钮
    sign_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_tv')

    # 收下奖励
    sign_reward_loc = (MobileBy.ID, 'com.smwl.x7market:id/sign_reward_count_down_tv')

    def sign_s(self):
        """
        签到成功
        :return:
        """
        self.wait_element_is_visible(self.sign_btn_loc, '签到按钮').click()
        try:
            text = self.wait_element_is_visible(self.sign_reward_loc, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('奖励弹窗异常')
            raise e

    def sign_f(self):
        """
        签到失败
        :return:
        """
        self.wait_element_is_visible(self.sign_btn_loc, '签到按钮').click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('定位toast异常')
            raise e

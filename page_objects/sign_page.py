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

    # 首页签到按钮
    sign_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/fragMain_sign_in_status_tv')

    # 内页签到按钮
    sign_btn_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_tv')

    # 签到成功
    sign_success_loc = (MobileBy.ID, 'com.smwl.x7market:id/home_sign_normal_reward_sign_success_tv')

    def sign_s(self):
        """
        签到成功
        :return:
        """
        self.wait_element_is_visible(self.sign_btn_loc, '点击首页签到按钮').click()
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/home_sign_normal_reward_sign_success_tv'):
                text = self.wait_element_is_visible(self.sign_success_loc, '获取控件文本').get_text()
                self.wait_element_is_visible(self.sign_success_loc, "关闭蒙版").click()
                return text
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/sign_in_tv'):
                text = self.wait_element_is_visible(self.sign_btn_loc2, '已签到').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('签到页面异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def sign_f(self):
        """
        签到失败：二次签到
        :return:
        """
        self.wait_element_is_visible(self.sign_btn_loc2, "点击签到内页按钮").click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('定位toast异常')
            raise e

    def sign_f2(self):
        """
        签到失败：切换账号签到
        :return:
        """
        self.wait_element_is_visible(self.sign_btn_loc, '点击首页签到按钮').click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('定位toast异常')
            raise e

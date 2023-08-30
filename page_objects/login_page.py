# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/17 10:52
# Author:xiaobin
# File:login_page.py
# Software:PyCharm

import time

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class LoginPage(AppBasePage, BaseCase):
    name = '登录页面'

    # 密码登录按钮
    password_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/password_login_tv')
    # 用户名输入框
    username_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/account_et')
    # 密码输入框
    password_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/login_password_et')
    # 登录按钮
    submit_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/login_ensure_tv')
    # 隐私政策勾选按钮
    privacy_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/login_protocol_iv')
    # 隐私政策提示按钮
    privacy_hint_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/item_normal_hint_tv')

    def login(self, username, password):
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/password_login_tv'):
                self.wait_element_is_visible(self.password_btn_loc, '密码登录按钮').click()
                self.wait_element_is_visible(self.username_input_loc, '输入账号').send_keys(username)
                self.wait_element_is_visible(self.password_input_loc, '输入密码').send_keys(password)
                self.wait_element_is_visible(self.submit_btn_loc, '点击登录').click()
                try:
                    if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                        self.logger.info('已勾选用户协议')
                        return self.get_toast_msg()
                    elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/item_normal_hint_tv'):
                        self.wait_element_is_visible(self.privacy_btn_loc).click()
                        self.wait_element_is_visible(self.submit_btn_loc, '点击登录').click()
                        self.logger.info('勾选用户协议成功')
                        return self.get_toast_msg()
                    else:
                        self.logger.error('没有捕获到页面上的元素')

                except Exception as e:
                    self.get_page_screenshot()
                    raise e

            else:
                self.wait_element_is_visible(self.username_input_loc, '输入账号').send_keys(username)
                self.wait_element_is_visible(self.password_input_loc, '输入密码').send_keys(password)
                self.wait_element_is_visible(self.submit_btn_loc, '点击登录').click()
                try:
                    if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                        self.logger.info('已勾选用户协议')
                        return self.get_toast_msg()
                    elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/item_normal_hint_tv'):
                        self.wait_element_is_visible(self.privacy_btn_loc).click()
                        self.wait_element_is_visible(self.submit_btn_loc, '点击登录').click()
                        self.logger.info('勾选用户协议成功')
                        return self.get_toast_msg()
                    else:
                        pass

                except Exception as e:
                    self.get_page_screenshot()
                    raise e

        except Exception as e:
            self.logger.info('目前处于账号密码登录页面')
            self.get_page_screenshot()
            raise e
        else:
            pass

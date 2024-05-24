# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/17 10:52
# Author:xiaobin
# File:login_page.py
# Software:PyCharm

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class LoginPage(AppBasePage, BaseCase):
    name = '登录页面'

    # 隐私政策同意按钮
    agree_policy_loc = (MobileBy.ID, 'com.smwl.x7market:id/privacy_policy_agree_tv')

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

    # 验证码登录按钮
    verification_login_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/verification_login_tv')

    # 手机号输入框
    phone_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/account_et')

    # 获取验证码按钮
    get_code_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/login_ensure_tv')

    # 验证码输入框1
    input_code_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_verification_tv1')

    # 一键登录
    one_click_login_loc = (MobileBy.ID, 'com.smwl.x7market:id/authsdk_login_view')

    # 一键登录同意按钮
    one_click_login_agree_btn = (MobileBy.ID, 'com.smwl.x7market:id/authsdk_checkbox_view')

    # 更多登录方式
    more_login_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="更多登录方式"]')

    # 登录须知弹窗
    login_notice_pop = (MobileBy.XPATH, '//android.widget.TextView[@text="登录需知"]')

    # 同意按钮
    agree_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/login_protocol_know_tv')

    def app_policy(self):
        """
        隐私政策
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/privacy_policy_top_content_tv'):
            self.logger.info('弹出隐私政策弹窗')
            self.wait_element_is_visible(self.agree_policy_loc, '同意').click()
        while True:
            if self.long_wait(MobileBy.XPATH, '//android.widget.TextView[@text="推荐"]'):
                self.logger.info('APP启动成功')
                break
            else:
                continue

    def login(self, username, password):
        """
        账号密码登录
        :param username:
        :param password:
        :return:
        """
        try:
            # 判断是否是授权登录页面
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/authorized_login_tv'):
                self.wait_element_is_visible(self.more_login_loc, '更多登录方式').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/password_login_tv'):
                    self.wait_element_is_visible(self.password_btn_loc, '密码登录按钮').click()
            # 判断是否在一键登录页面
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/authsdk_login_view'):
                self.wait_element_is_visible(self.more_login_loc, '更多登录方式').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/password_login_tv'):
                    self.wait_element_is_visible(self.password_btn_loc, '密码登录按钮').click()
            # 判断是否在验证码登录页面
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/password_login_tv'):
                self.wait_element_is_visible(self.password_btn_loc, '密码登录按钮').click()
            else:
                self.logger.info('当前处于账号密码登录页面')
        except Exception as e:
            self.logger.error('目前不在登录页面')
            self.get_page_screenshot()
            raise e
        self.delay(0.5)
        # 进入账号密码登录页面
        self.wait_element_is_visible(self.username_input_loc, '输入账号').send_keys(username)
        self.wait_element_is_visible(self.password_input_loc, '输入密码').send_keys(password)
        self.wait_element_is_visible(self.submit_btn_loc, '点击登录').click()
        try:
            # 判断是否存在toast提示，如果有toast，则认为已经勾选用户协议
            if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                self.logger.info('已勾选用户协议')
            # 判断是否出现登录弹窗
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/login_protocol_know_tv'):
                self.wait_element_is_visible(self.agree_btn_loc,"同意并登录").click()
                self.delay(1)
                self.logger.info('勾选用户协议并登录成功')
            else:
                self.logger.error('没有捕获到页面上的元素')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def mobilephone_login(self, phone):
        """
        手机号获取验证码
        :param phone:
        :return:
        """
        try:
            # 判断是否是授权登录页面
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/authorized_login_tv'):
                self.wait_element_is_visible(self.more_login_loc, '更多登录方式').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/verification_login_tv'):
                    self.wait_element_is_visible(self.verification_login_btn_loc, '验证码登录按钮').click()
            # 判断是否存在一键登录按钮
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/authsdk_login_view'):
                self.wait_element_is_visible(self.more_login_loc, '更多登录方式').click()
                # 判断是否在验证码登录页面
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/verification_login_tv'):
                    self.wait_element_is_visible(self.verification_login_btn_loc, '验证码登录按钮').click()
                # 判断是否在验证码登录页面
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/verification_login_tv'):
                self.wait_element_is_visible(self.verification_login_btn_loc, '验证码登录按钮').click()
        except Exception as e:
            self.logger.error('当前页面无法登录')
            self.get_page_screenshot()
            raise e

        # 在验证码页面进行登录操作
        self.wait_element_is_visible(self.phone_input_loc, '手机号输入框').click()
        self.wait_element_is_visible(self.phone_input_loc, '输入手机号').send_keys(phone)
        LoginPage.clear_message(self)
        self.delay(2)
        self.wait_element_is_visible(self.get_code_btn_loc, '获取验证码').click()
        try:
            # 判断是否有登录弹窗
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/login_protocol_know_tv'):
                self.wait_element_is_visible(self.agree_btn_loc,'同意并登录').click()
                self.delay(1)
                self.logger.info('存在登录弹窗')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def code_login(self, code):
        """
        测试验证码
        :param code:
        :return:
        """
        # 获取验证码登录
        # code = LoginPage.get_code(self)
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/myView_verification_tv1'):
                self.logger.info('当前在输入验证码页面')
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/login_protocol_know_tv'):
                self.wait_element_is_visible(self.agree_btn_loc,'同意并登录').click()
                self.logger.info('当前在登录弹窗页面')
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/login_ensure_tv'):
                self.wait_element_is_visible(self.get_code_btn_loc, '再次获取验证码').click()
                self.logger.info('当前在获取验证码页面')
            else:
                self.get_page_screenshot()
                self.logger.error('当前不知道在哪个页面')
            self.delay(2)
            self.wait_element_is_visible(self.input_code_loc, '输入验证码第一位').click()
            for i in code:
                self.set_press_code(i)
            self.delay(2)
        except Exception as e:
            self.logger.error(e)
            self.get_page_screenshot()
            raise e

    def one_click_login(self):
        """
        一键登录
        :return:
        """
        self.wait_element_is_visible(self.one_click_login_loc, '一键登录').click()
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/item_normal_hint_tv'):
                self.wait_element_is_visible(self.one_click_login_agree_btn).click()
                self.wait_element_is_visible(self.one_click_login_loc, '一键登录').click()
            else:
                self.logger.info('已勾选用户协议')
                self.logger.info('已登录')
        except Exception as e:
            self.get_page_screenshot()
            raise e

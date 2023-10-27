# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/14 16:01
# Author:xiaobin
# File:settings_page.py
# Software:PyCharm
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage

class SettingsPage(AppBasePage):
    name = '设置页面'

    # 退出按钮
    loginout_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="退出登录"]')

    # 确认退出登录
    confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    # 安全与绑定
    security_btn_loc = (MobileBy.XPATH, '//*[@text="安全与绑定"]')
    # 实名认证
    authentication_btn_loc = (MobileBy.XPATH, '//*[@text="实名认证"]')
    # 真实姓名
    realname_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[1]')
    # 身份证号码
    idcard_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[2]')
    # 确认提交按钮
    submission_btn_loc = (MobileBy.XPATH, '//*[@text="确认提交"]')

    def logout(self):
        """
        退出登录
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="退出登录"]'):
                self.wait_element_is_visible(self.loginout_btn_loc, '退出登录').click()
                self.wait_element_is_visible(self.confirm_btn_loc, '确认退出按钮').click()
                self.logger.info('退出登录成功')
            else:
                self.logger.info('当前处于未登录状态')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def security(self):
        """
        进入安全与绑定
        :return:
        """
        try:
            self.wait_element_is_visible(self.security_btn_loc,'安全与绑定').click()
            if self.wait(MobileBy.XPATH,'//*[@text="去认证"]'):
                self.wait_element_is_visible(self.authentication_btn_loc, '实名认证').click()
            else:
                self.logger.info('当前处于已实名状态')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def authentication(self):
        """
        实名认证
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//*[@text="根据国家相关法律，需要进行实名认证"]'):
                self.wait_element_is_visible(self.realname_input_loc, '姓名').send_keys('陈铭')
                self.wait_element_is_visible(self.idcard_input_loc, '身份证号码').send_keys('500104199807270010')
                self.wait_element_is_visible(self.submission_btn_loc, '确认提交').click()
                if self.wait(MobileBy.XPATH, '//*[@text="恭喜你，验证成功"]'):
                    self.logger.info('实名认证成功')
                else:
                    self.get_page_screenshot()
                    self.logger.error('实名认证失败')
            else:
                self.get_page_screenshot()
                self.logger.error('实名认证页面异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e
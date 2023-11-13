# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: authentication.py
# @Author:hejunrong
# @Time : 2023/11/2 11:55

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class Authentication(AppBasePage, BaseCase):
    name = '实名认证'

    # 立即认证
    authenticate_btn_loc = (MobileBy.XPATH, '//*[@text="立即认证"]')

    # 真实姓名
    realname_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[1]')

    # 身份证号码
    idcard_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[2]')

    # 确认提交按钮
    submission_btn_loc = (MobileBy.XPATH, '//*[@text="确认提交"]')

    # 认证成功text
    authentication_success = (MobileBy.XPATH, '//*[@text="恭喜你，验证成功"]')


    def authentication_popur(self):
        """
        认证弹窗
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn'):
                self.logger.info('实名认证弹窗正常')
                self.wait_element_is_visible(self.authenticate_btn_loc, '立即认证').click()
            else:
                pass
        except Exception as e:
            self.logger.error('实名认证弹窗异常')
            raise e


    def to_authentication(self,name,IDcard):
        """
        实名认证
        :param name:
        :param IDcard:
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//*[@text="根据国家相关法律，需要进行实名认证"]'):
                self.wait_element_is_visible(self.realname_input_loc, '姓名').send_keys(name)
                self.wait_element_is_visible(self.idcard_input_loc, '身份证号码').send_keys(IDcard)
                self.wait_element_is_visible(self.submission_btn_loc, '确认提交').click()
                if self.wait(MobileBy.XPATH, '//*[@text="恭喜你，验证成功"]'):
                    text = self.wait_element_is_visible(self.authentication_success,'获取文本信息').get_text()
                    return text
                else:
                    pass
            else:
                self.get_page_screenshot()
                self.logger.error('实名认证页面异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e
# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/14 16:01
# Author:Test-hejunrong
# File:settings_page.py
# Software:PyCharm

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage

class SettingsPage(AppBasePage, BaseCase):
    name = '设置页面'

    # 退出按钮
    quit_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("退出登录")')

    # 确定按钮
    sure_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("确定")')

    # 确认按钮
    confirm_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("确认")')

    # 安全与绑定
    security_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("安全与绑定")')

    # 实名认证
    authentication_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("实名认证")')

    # 通用设置
    general_setting_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("通用设置")')

    # 清除缓存
    clear_cache_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("清除缓存")')

    # 密码输入框
    password_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/smallhao_alertdialog_tv_message')

    # 正式预发
    pre_release_loc = (MobileBy.ID, 'com.smwl.x7market:id/net_pre_prod_tv')

    # 取消按钮
    cancel_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("取消")')

    def logout(self):
        """
        退出登录
        :return:
        """
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("退出登录")'):
                self.wait_element_is_visible(self.quit_btn_loc, '退出登录').click()
                self.wait_element_is_visible(self.sure_btn_loc, '确定按钮').click()
                self.logger.info('退出登录成功')
            elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("未登录")'):
                self.logger.info('当前处于未登录状态')
            else:
                self.get_page_screenshot()
                self.logger.error('当前不在登录页面')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def entet_authentication(self):
        """
        进入实名认证
        :return:
        """
        try:
            self.wait_element_is_visible(self.security_btn_loc, '安全与绑定').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("去认证")'):
                self.wait_element_is_visible(self.authentication_btn_loc, '实名认证').click()
            else:
                self.logger.info('当前处于已实名状态')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def clear_cache(self):
        """
        APP内清除缓存
        :return:
        """
        self.wait_element_is_visible(self.general_setting_loc, '通用设置').click()
        self.wait_element_is_visible(self.clear_cache_loc, '清除缓存').click()
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn'):
                self.wait_element_is_visible(self.confirm_btn_loc, '确认').click()
            else:
                self.get_page_screenshot()
                self.logger.error('清除缓存失败')
        except Exception as e:
            raise e

    def link_pre_release(self, code):
        """
        APP连接正式预发
        :return:
        """
        self.wait_element_is_visible(self.general_setting_loc, '通用设置').click()
        max_clicks = 30

        # 快速连续点击
        for _ in range(max_clicks):
            self.wait_element_is_visible(self.general_setting_loc, '通用设置').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("取消")'):
                break
        else:
            self.logger.error('超过最大点击次数，未能进入后门页面')
            raise Exception('超过最大点击次数，未能进入后门页面')
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/smallhao_alertdialog_tv_title'):
                self.wait_element_is_visible(self.password_input_loc, '输入后门密码').send_keys(code)
                self.wait_element_is_visible(self.sure_btn_loc, '确定').click()
                self.delay(1)
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("已连接正式预发")'):
                self.logger.info('已连接正式预发')
                self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
            else:
                self.wait_element_is_visible(self.pre_release_loc, '连接正式预发').click()
                self.delay(1)
                self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
            text = '正式预发'
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: realname_page.py
# @Author: Test-hejunrong
# @Time: 2025/10/16 11:33

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage

class Authentication(AppBasePage, BaseCase):
    name = '实名认证'

    # 月卡购买
    buy_card_loc = (MobileBy.ID, 'com.smwl.x7market:id/btn_buy_card')

    # 确认购买
    confirm_buy_loc = (MobileBy.ID, 'com.smwl.x7market:id/consume_pay_confirm_pay_tv')

    # 云试玩
    cloud_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_cloud_try_tv')

    # 立即认证
    auth_btn = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    # 姓名输入框
    realname_input = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText").instance(0)')

    # 身份证号码输入框
    idcard_input = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.EditText").instance(1)')

    # 确定按钮
    confirm_btn = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("确定")')

    # 返回按钮
    back_btn = (MobileBy.ID, 'com.smwl.x7market:id/imageview_title_left')

    def go_to_authentication_page(self):
        """
        立即认证
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/btn_buy_card'):
                self.wait_element_is_visible(self.buy_card_loc, '月卡购买').click()
                self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').click()
                self.wait_element_is_visible(self.auth_btn, '立即认证').click()
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_cloud_try_tv'):
                self.wait_element_is_visible(self.cloud_game_loc, '云试玩').click()
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)
            raise e

    def realname_authentication(self, name, id):
        """
        实名认证
        :param name: 姓名
        :param id: 身份证号码
        :return:
        """
        # 输入姓名
        self.wait_element_is_visible(self.realname_input, '输入姓名').send_keys(name)
        # 输入身份证号码
        self.wait_element_is_visible(self.idcard_input, '输入身份证号码').send_keys(id)
        # 点击确定按钮
        self.wait_element_is_visible(self.confirm_btn, '点击确定按钮').click()
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("确定")'):
                text = '实名认证失败'
                return text
            elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("实名认证成功！")'):
                text = '实名认证成功'
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('实名认证异常')
                raise Exception('实名认证异常')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('实名认证失败')
            raise e

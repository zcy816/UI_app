# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: voucher_page.py
# @Author:hejunrong
# @Time : 2023/11/2 15:44

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class VoucherPage(AppBasePage, BaseCase):
    name = '代金券页面'

    # 代金券
    voucher_title_loc = (MobileBy.ID, "com.smwl.x7market:id/center_title")

    # 代金券规则
    voucherrule_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/imageview_title_right')

    # 我知道了
    know_btn_loc = (MobileBy.XPATH, '//*[@text="我知道了"]')


    def voucher(self):
        """
        代金券判断
        :return:
        """
        if self.wait(MobileBy.XPATH, "//*[@text='待使用']") and self.wait(MobileBy.XPATH, "//*[@text='已使用']") and self.wait(MobileBy.XPATH, "//*[@text='已过期']"):
            text = self.wait_element_is_visible(self.voucher_title_loc,'获取按钮文本').get_text()
            self.logger.info('代金券页面正常')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('代金券页面异常')


    def voucher_rule(self):
        """
        代金券规则
        :return:
        """
        self.wait_element_is_visible(self.voucherrule_btn_loc,'代金券规则').click()
        if self.wait(MobileBy.XPATH, "//*[@text='小7温馨提示']"):
            text = self.wait_element_is_visible(self.know_btn_loc, '获取控件文本').get_text()
            self.logger.info('代金券规则弹窗正常')
            return text
        else:
            self.get_page_screenshot()
            self.logger.info('代金券规则弹窗异常')
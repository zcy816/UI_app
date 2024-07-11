# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: reserve_page.py
# @Author: Test-hejunrong
# @Time: 2024/6/17 10:05

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class ReservePage(AppBasePage, BaseCase):
    name = '游戏预约'

    # 预约按钮
    reserve_btn_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/subscribe_tv"])[1]')

    # 确定按钮
    confirm_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="确定"]')

    # 一键获取
    get_permission_loc = (MobileBy.ID, 'com.smwl.x7market:id/request_tv')

    # 取消预约
    cancel_reserve_loc = (MobileBy.ID, 'com.smwl.x7market:id/mine_cancel_iv')

    # 去预约
    go_reserve_loc = (MobileBy.ID, 'com.smwl.x7market:id/common_no_data_to_next_tv')

    def reserve_game(self):
        """
        预约游戏
        :return:
        """
        self.wait_element_is_visible(self.reserve_btn_loc, '预约').click()
        if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="日历提醒"]'):
            self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
        if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="小7手游需获取如下权限"]'):
            self.wait_element_is_visible(self.get_permission_loc, '一键获取').click()
            self.system_allow_permission()
        text = self.wait_element_is_visible(self.reserve_btn_loc, '获取控件文本').get_text()
        return text

    def cancel_reserve(self):
        """
        取消预约
        :return:
        """
        self.wait_element_is_visible(self.cancel_reserve_loc, '取消预约').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/title_tv'):
            self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
        text = self.wait_element_is_visible(self.go_reserve_loc, '获取控件文本').get_text()
        return text

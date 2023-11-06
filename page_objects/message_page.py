# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: message_page.py
# @Author:hejunrong
# @Time : 2023/11/2 15:30

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class CommunityPage(AppBasePage, BaseCase):
    name = '私信消息'

    # 右上角删除
    delete_top_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_rightTitle_tv')

    # 选择第一条消息
    select_btn_loc = (
    MobileBy.XPATH, '(//android.widget.CheckBox[@resource-id="com.smwl.x7market:id/item_messagecenter_delete_cb"])[1]')

    # 全选
    select_all_message = (MobileBy.ID, 'com.smwl.x7market:id/act_messagecenter_all_cb')

    # 底部删除
    delete_bottom_loc = (MobileBy.ID, 'com.smwl.x7market:id/act_messagecenter_delete_tv')

    def delete_message(self):
        """
        删除一条消息
        :return:toast:删除成功
        """
        self.wait_element_is_visible(self.delete_top_loc,'删除').click()
        self.wait_element_is_visible(self.select_btn_loc,'选择第一条消息').click()
        self.wait_element_is_visible(self.delete_bottom_loc, '确认删除').click()

    def delete_all_message(self):
        """
        批量删除消息
        :return:toast:删除成功
        """
        self.wait_element_is_visible(self.delete_top_loc, '删除').click()
        self.wait_element_is_visible(self.select_all_message, '全选').click()
        self.wait_element_is_visible(self.delete_bottom_loc, '确认删除').click()
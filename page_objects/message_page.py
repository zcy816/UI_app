z# !/usr/bin/env python3.12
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

class MessagePage(AppBasePage, BaseCase):
    name = '私信消息'

    # 消息通知数量
    message_num_loc = (MobileBy.ID,'com.smwl.x7market:id/act_messageCenter_message_point_tv')

    # 返回按钮
    back_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/imageview_title_left')

    # 右上角删除
    delete_top_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_rightTitle_tv')

    # 点击第一条消息
    click_message = (MobileBy.XPATH, '(//android.widget.FrameLayout[@resource-id="com.smwl.x7market:id/interaction_message_shadow_fl"])[1]/android.widget.RelativeLayout')

    # 选择第一条消息
    select_message = (MobileBy.XPATH, '(//android.widget.CheckBox[@resource-id="com.smwl.x7market:id/item_messagecenter_delete_cb"])[1]')

    # 全选
    select_all_message = (MobileBy.ID, 'com.smwl.x7market:id/act_messagecenter_all_cb')

    # 底部删除
    delete_bottom_loc = (MobileBy.ID, 'com.smwl.x7market:id/act_messagecenter_delete_tv')


    def view_message(self):
        """
        查看消息
        :return:
        """
        text1 = self.wait_element_is_visible(self.message_num_loc, '查看消息数量').get_text()
        self.wait_element_is_visible(self.click_message, '查看第一条消息').click()
        try:
            if self.wait(MobileBy.XPATH,'//*[@text="系统消息"]') or self.wait(MobileBy.XPATH,'//*[@text="活动通知"]') or self.wait(MobileBy.XPATH,'//*[@text="到账提醒"]') or self.wait(MobileBy.XPATH,'//*[@text="群聊通知"]') or self.wait(MobileBy.XPATH,'//*[@text="推广信息"]'):
                self.wait_element_is_visible(self.back_btn_loc, '返回').click()
                text2 = self.wait_element_is_visible(self.message_num_loc, '查看消息数量').get_text()
                return text1,text2
            else:
                self.get_page_screenshot()
                self.logger.error('消息为非文本类消息')
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def delete_message(self):
        """
        删除一条消息
        :return:
        toast:删除成功
        """
        self.wait_element_is_visible(self.delete_top_loc,'删除').click()
        self.wait_element_is_visible(self.select_message,'选择第一条消息').click()
        self.wait_element_is_visible(self.delete_bottom_loc, '确认删除').click()


    def delete_all_message(self):
        """
        批量删除消息
        :return:
        toast:删除成功
        """
        self.wait_element_is_visible(self.delete_top_loc, '删除').click()
        self.wait_element_is_visible(self.select_all_message, '全选').click()
        self.wait_element_is_visible(self.delete_bottom_loc, '确认删除').click()
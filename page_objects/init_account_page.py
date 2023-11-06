# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: init_account_page.py
# @Author:hejunrong
# @Time : 2023/11/6 12:28

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class InitAccountPage(AppBasePage, BaseCase):
    name = '开局号'


    # 游戏区服
    game_district = (MobileBy.XPATH,'(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/arrow_iv"])[1]')

    # 最新区服
    last_district = (MobileBy.XPATH,'//androidx.recyclerview.widget.RecyclerView[@resource-id="com.smwl.x7market:id/area_rv"]/android.widget.LinearLayout[1]/android.widget.LinearLayout')

    # 角色分类
    role_sort = (MobileBy.XPATH, '(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/arrow_iv"])[2]')

    # 第一个角色
    first_role = (MobileBy.XPATH,'//androidx.recyclerview.widget.RecyclerView[@resource-id="com.smwl.x7market:id/init_account_select_button_rv"]/android.widget.LinearLayout[1]')

    # 完成
    finish_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/classify_list_finish_tv')

    # 更多
    more_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/myView_title_detail_more_iv')

    # 规则说明
    rule_description_loc = (MobileBy.ID,'//android.widget.TextView[@text="规则说明"]')

    # 上架提醒
    list_remind_loc = (MobileBy.ID,'//android.widget.TextView[@text="上架提醒"]')


    def switch_district(self):
        """
        切换游戏区服
        :return:
        """
        self.wait_element_is_visible(self.game_district,'下拉游戏区服').click()
        self.wait_element_is_visible(self.last_district,'最新区服').click()

    def switch_role(self):
        """
        分类选择角色
        :return:
        """
        self.wait_element_is_visible(self.role_sort,'下拉角色分类').click()
        self.wait_element_is_visible(self.first_role,'选择第一个角色').click()
        self.wait_element_is_visible(self.finish_btn_loc,'完成').click()

    def rule_description(self):
        """
        规则说明
        :return:
        """
        self.wait_element_is_visible(self.more_btn_loc,'更多').click()
        self.wait_element_is_visible(self.rule_description_loc,'规则说明').click()

    def list_remind(self):
        """
        上架提醒
        :return:
        """
        self.wait_element_is_visible(self.more_btn_loc, '更多').click()
        self.wait_element_is_visible(self.list_remind_loc, '上架提醒').click()
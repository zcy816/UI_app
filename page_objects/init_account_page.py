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
from page_objects.Recovery_page import RecoveryPage
from appium import webdriver

class InitAccountPage(AppBasePage, BaseCase):
    name = '开局号'


    # 游戏区服
    game_district = (MobileBy.XPATH,'(//android.widget.TextView[@resource-id="com.smwl.x7market:id/select_tv"])[1]')

    # 第二个区服
    second_district = (MobileBy.XPATH,'//androidx.recyclerview.widget.RecyclerView[@resource-id="com.smwl.x7market:id/area_rv"]/android.widget.LinearLayout[2]/android.widget.LinearLayout')

    # 角色分类
    role_sort = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/select_tv"])[2]')

    # 第一个角色
    first_role = (MobileBy.XPATH,'//androidx.recyclerview.widget.RecyclerView[@resource-id="com.smwl.x7market:id/init_account_select_button_rv"]/android.widget.LinearLayout[1]')

    # 完成
    finish_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/classify_list_finish_tv')

    # 返回
    back_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/myView_title_back_iv')

    # 更多
    more_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/myView_title_detail_more_iv')

    # 规则说明
    rule_description_loc = (MobileBy.XPATH,'//*[@text="规则说明"]')

    # 规则内容
    rule_content_loc = (MobileBy.XPATH,'(//android.widget.TextView[@resource-id="com.smwl.x7market:id/arena_rule_content"])[1]')

    # 上架提醒
    list_remind_loc = (MobileBy.XPATH,'//android.widget.TextView[@text="上架提醒"]')

    # 添加提醒
    add_remind_loc = (MobileBy.ID,'com.smwl.x7market:id/add_reminder_button_ll')

    # 第一个区服
    first_district = (MobileBy.XPATH,'//androidx.recyclerview.widget.RecyclerView[@resource-id="com.smwl.x7market:id/choose_server_recyclerView"]/android.widget.LinearLayout[1]')

    # 第一个角色
    first_role2 = (MobileBy.XPATH,'//androidx.recyclerview.widget.RecyclerView[@resource-id="com.smwl.x7market:id/choose_role_recyclerView"]/android.widget.LinearLayout[1]')

    # 提交
    submit_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/choose_role_commit_tv')

    # 上架提醒内容
    remind_content_loc = (MobileBy.XPATH,'(//android.widget.TextView[@resource-id="com.smwl.x7market:id/content_tv"])[3]')

    # 设置
    set_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/remind_set_tv')

    # 删除
    delete_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/modify_shelf_remind_delete_tv')

    # 删除提醒内容
    delete_remind_content = (MobileBy.XPATH,'//android.widget.TextView[@text="您还没有添加上架提醒"]')


    def switch_district(self):
        """
        游戏区服筛选
        :return:
        """
        text1 = self.wait_element_is_visible(self.game_district, '获取控件文本').get_text()
        self.wait_element_is_visible(self.game_district,'下拉游戏区服').click()
        self.wait_element_is_visible(self.second_district,'选择第二个区服').click()
        text2 = self.wait_element_is_visible(self.game_district, '获取控件文本').get_text()
        return text1,text2


    def switch_role(self):
        """
        角色分类筛选
        :return:
        """
        text1 = self.wait_element_is_visible(self.role_sort,'获取控件文本').get_text()
        self.wait_element_is_visible(self.role_sort,'下拉角色分类').click()
        self.wait_element_is_visible(self.first_role,'选择第一个角色').click()
        self.wait_element_is_visible(self.finish_btn_loc,'完成').click()
        text2 = self.wait_element_is_visible(self.role_sort,'获取控件文本').get_text()
        return text1,text2


    def rule_description(self):
        """
        规则说明
        :return:
        """
        self.wait_element_is_visible(self.more_btn_loc,'更多').click()
        self.wait_element_is_visible(self.rule_description_loc,'规则说明').click()
        text = self.wait_element_is_visible(self.rule_content_loc,'获取控件文本').get_text()
        self.wait_element_is_visible(self.back_btn_loc,'返回开局号列表').click()
        return text


    def list_remind(self):
        """
        添加上架提醒
        :return:
        """
        self.wait_element_is_visible(self.more_btn_loc, '更多').click()
        self.wait_element_is_visible(self.list_remind_loc, '上架提醒').click()
        self.wait_element_is_visible(self.add_remind_loc, '添加提醒').click()
        self.wait_element_is_visible(self.first_district, '选择区服').click()
        self.wait_element_is_visible(self.first_role2, '选择角色').click()
        self.wait_element_is_visible(self.submit_btn_loc, '提交').click()
        text = self.wait_element_is_visible(self.remind_content_loc, '获取控件文本').get_text()
        return text


    def delete_remind(self):
        """
        删除上架提醒
        :return:
        """
        self.wait_element_is_visible(self.set_btn_loc,'设置').click()
        self.wait_element_is_visible(self.delete_btn_loc,'删除').click()
        text = self.wait_element_is_visible(self.delete_remind_content,'获取控件文本').get_text()
        return text


if __name__ == '__main__':
    from appium import webdriver
    from appium.webdriver.common.mobileby import MobileBy
    from common.base_case import BaseCase
    from page_objects.Game_page import GamePage

    desird_caps = {
        "platformName": "Android",
        "deviceName": "79URX19327008558",
        "appPackage": "com.smwl.x7market",
        # "automationName": 'UIAutomator2',
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        "unicodeKeyboard": True,
        # 不清理缓存数据
        'noReset': True
        # 测试前后会卸载相关APP，必现搭配APP参数使用，否则会报错
        # 'fullReset': True,
        # 'app': 'D:../xx.apk'
    }

    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    page = RecoveryPage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('回收')
    page.enter_init_account_list()
    iap = InitAccountPage(driver)
    iap.rule_description()
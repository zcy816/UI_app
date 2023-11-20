# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: Recovery_page.py
# @Author:hejunrong
# @Time : 2023/10/17 19:05

import time
from appium.webdriver.common.mobileby import MobileBy

import settings
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from page_objects.login_page import LoginPage

class RecoveryPage(AppBasePage):
    name = '回收页面'

    # 购买按钮
    emption_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/deal_home_purchase_layout')

    # 回收按钮
    recovery_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/deal_home_recycle_layout')

    # 出售按钮
    sell_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/deal_home_sell_layout')

    # 开局号按钮
    init_account_loc = (MobileBy.ID,'com.smwl.x7market:id/deal_home_init_account_layout')

    # 记录按钮
    record_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/deal_home_record_layout')

    # 搜索游戏框
    search_game = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 角色信息列表
    role_list = (MobileBy.ID, 'com.smwl.x7market:id/item_choice_sellgame_top_rl')

    # 角色详情页
    role_details = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/item_frag_deal_buyaccount_tv_describe"])[1]')

    # 开局号列表页
    init_account_list = (MobileBy.XPATH, '(//android.view.ViewGroup[@resource-id="com.smwl.x7market:id/item_init_account_cl"])[1]')

    # 开局号列表页价格
    init_account_price = (MobileBy.XPATH,'(//android.widget.TextView[@resource-id="com.smwl.x7market:id/trumpet_amount_tv"])[1]')

    # 开局号详情页
    init_account_details1 = (MobileBy.XPATH, '(//android.view.ViewGroup[@resource-id="com.smwl.x7market:id/root_cl"])[1]')
    init_account_details2 = (MobileBy.XPATH, '(//android.view.ViewGroup[@resource-id="com.smwl.x7market:id/root_cl"])[2]')

    # 开局号特殊说明
    special_remarks_title = (MobileBy.XPATH, '//*[@text="开局号特殊说明"]')

    # 当天不再提醒
    close_remind_loc = (MobileBy.ID,'com.smwl.x7market:id/x7_select_iv')

    # 我知道了
    know_btn_loc = (MobileBy.XPATH, '//*[@text="我知道了"]')

    # 右上角提醒toast
    remind_toast = (MobileBy.ID,'com.smwl.x7market:id/item_normal_hint_tv')



    def enter_emption_page(self):
        """
        进入购买页面
        :return:
        """
        self.wait_element_is_visible(self.emption_btn_loc, '进入购买页面').click()


    def enter_recovery_page(self):
        """
        进入回收页面
        :return:
        """
        self.wait_element_is_visible(self.recovery_btn_loc, '进入回收页面').click()


    def enter_sell_page(self):
        """
        进入出售页面
        :return:
        """
        self.wait_element_is_visible(self.sell_btn_loc, '进入出售页面').click()


    def enter_init_account_page(self):
        """
        进入开局号页面
        :return:
        """
        self.wait_element_is_visible(self.init_account_loc, '进入开局号页面').click()


    def enter_record_page(self):
        """
        进入记录页面
        :return:
        """
        self.wait_element_is_visible(self.record_btn_loc, '进入记录页面').click()


    def enter_roles_details(self,gamename):
        """
        进入角色详情页
        :return:
        """
        self.wait_element_is_visible(self.emption_btn_loc, '购买').click()
        self.wait_element_is_visible(self.search_game, '搜索游戏').send_keys(gamename)
        self.wait_element_is_visible(self.search_btn_loc, '点击搜索').click()
        self.wait_element_is_visible(self.role_list, '进入角色信息列表').click()
        self.wait_element_is_visible(self.role_details, '进入角色详情页').click()


    def enter_init_account_list(self):
        """
        进入开局号列表页
        :return:
        """
        self.wait_element_is_visible(self.init_account_loc, '进入开局号页面').click()
        self.wait_element_is_visible(self.init_account_list, '进入开局号列表页').click()

    def close_init_account_popup(self):
        """
        关闭开局号列表页弹窗
        :return:
        """
        if self.wait(MobileBy.XPATH,'//*[@text="开局号特殊说明"]'):
            self.wait_element_is_visible(self.close_remind_loc, '当天不再提醒').click()
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
        else:
            pass

    def close_init_account_toast(self):
        """
        关闭开局号列表toast
        :return:
        """
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/item_normal_hint_tv'):
            self.wait_element_is_visible(self.remind_toast,'去掉右上角提醒toast').click()
        else:
            pass


    def enter_init_account_details(self):
        """
        进入开局号详情页
        :return:
        """
        if self.wait_element_is_visible(self.init_account_price,'价格').get_text() == '0.00':
            self.wait_element_is_visible(self.init_account_details2, '进入开局号详情页1').click()
        else:
            self.wait_element_is_visible(self.init_account_details1,'进入开局号详情页2').click()


if __name__ == '__main__':
    from appium import webdriver

    desird_caps = {
        "platformName": "Android",
        "platformVersion": "10",
        # "deviceName": "emulator-5560",
        "deviceName": "79URX19327008558",
        "appPackage": "com.smwl.x7market",
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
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
    page.enter_roles_details()
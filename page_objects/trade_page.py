# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: trade_page.py
# @Author:hejunrong
# @Time : 2023/10/30 15:29

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class TradePage(AppBasePage, BaseCase):
    name = '交易页面'

    # 搜索游戏框
    search_game = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 进入角色信息列表
    roles_list = (MobileBy.XPATH, '//android.widget.LinearLayout[1]/android.widget.LinearLayout/android.view.ViewGroup[1]')

    # 交易成交记录按钮
    transaction_record_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/record_of_transaction_tv')

    # 进入角色详情页
    role_game = (MobileBy.XPATH, '//android.widget.LinearLayout[1]/android.widget.FrameLayout/android.view.ViewGroup')

    # 角色信息详情页下载按钮
    role_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_download_state_tv')

    # 确定按钮
    confirm_btn_loc = (MobileBy.XPATH, '//*[@text="确定"]')


    # def emption_search(self,gamename):
    #     """
    #     角色信息搜索
    #     :param gamename:
    #     :return:
    #     """
    #     if self.wait(MobileBy.ID, 'com.smwl.x7market:id/search_content'):
    #         self.wait_element_is_visible(self.search_game, '搜索游戏').send_keys(gamename)
    #         self.wait_element_is_visible(self.search_btn_loc, '点击搜索').click()
    #         text1 = self.wait_element_is_visible(MobileBy.XPATH,'//*[@text={}]'.format(gamename)).get_text()
    #         self.logger.info('搜索游戏小号功能正常')
    #         return text1
    #     else:
    #         self.get_page_screenshot()
    #         self.logger.error('搜索游戏小号功能异常')
    #
    #
    # def to_roles_list(self):
    #     """
    #     进入角色信息列表
    #     :return:
    #     """
    #     self.wait_element_is_visible(self.roles_list, '进入角色信息列表').click()
    #     if self.wait(MobileBy.ID, 'com.smwl.x7market:id/record_of_transaction_tv'):
    #         text2 = self.wait_element_is_visible(self.transaction_record_btn_loc, '获取控件文本').get_text()
    #         self.logger.info('角色信息列表正常')
    #         return text2
    #     else:
    #         self.logger.error('角色信息列表异常')
    #         self.get_page_screenshot()
    #
    #
    # def to_roles_game(self):
    #     """
    #     进入角色详情页
    #     :return:
    #     """
    #     self.wait_element_is_visible(self.roles_game, '进入角色信息详情页').click()
    #     if self.wait(MobileBy.ID,'com.smwl.x7market:id/title_right_forRule_tv'):
    #         self.logger.info('角色信息详情页正常')
    #     else:
    #         self.logger.error('角色信息详情页异常')
    #         self.get_page_screenshot()

    def role_download(self):
        """
        角色详情页下载功能
        :param btn_loc:
        :return:
        """
        self.wait_element_is_visible(self.role_download_btn_loc,'点击下载按钮').click()
        try:
            text = self.get_toast_msg()
            return text
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('流量提醒弹窗正常')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                return self.get_toast_msg()
            else:
                self.logger.error('小7温馨提示未出现')
                raise e
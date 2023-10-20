# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: download_page.py
# @Author:hejunrong
# @Time : 2023/10/17 9:52

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class DownloadPage(AppBasePage, BaseCase):
    name = '游戏下载'

# 搜索游戏框
    search_game = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

# 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

# 进入游戏详情页
    alsp_game = (MobileBy.XPATH,'//*[@text="爱琳诗篇-新征程"]')

# 游戏详情页礼包title
    details_gift = (MobileBy.ID,'com.smwl.x7market:id/game_detail_gift_tv')

# 详情页下载按钮
    details_download_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/game_detail_download_tv')

# 系统取消安装按钮
    cancel_install_btn_loc = (MobileBy.XPATH,'//*[@text="取消"]')


# 交易成交记录按钮
    transaction_record_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/record_of_transaction_tv')

# 售价￥80title
    money_title = (MobileBy.XPATH,'//*[@text="80"]')

# 角色信息详情页下载按钮
    roles_download_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/game_download_state_tv')

# 个人中心下载按钮
    center_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/mine_download_tv')
# 下载安装按钮
    install_btn_loc = (MobileBy.XPATH,'//android.view.ViewGroup[1]/android.widget.TextView[4]')

# 流量提醒弹窗-确定按钮
    confirm_btn_loc = (MobileBy.XPATH,'//*[@text="确定"]')
# 设备提醒弹窗-我知道了按钮
#     know_btn_loc = (MobileBy.XPATH,'//*[@text="我知道了"]')

# 下载操作按钮
    download_operation_btn_loc = (MobileBy.XPATH,'//android.view.ViewGroup[1]/android.widget.LinearLayout')
# 取消下载按钮
    cancel_download_btn_loc = (MobileBy.XPATH,'//*[@text="取消下载"]')
# 确认取消按钮
    confirm_cancel_btn_loc= (MobileBy.XPATH,'//*[@text="确认取消"]')
# toast提示
    toast_title = (MobileBy.XPATH,'//*[@class="android.widget.Toast"]')

    # 进入游戏详情页
    def home_search(self):
        if self.wait(MobileBy.XPATH,'//*[@text="请输入游戏名"]'):
            self.wait_element_is_visible(self.search_game,'搜索游戏').send_keys('爱琳诗篇')
            self.wait_element_is_visible(self.search_btn_loc,'点击搜索').click()
            text1 = self.wait_element_is_visible(self.alsp_game,'获取搜素结果文本').get_text()
            self.logger.info('搜索游戏功能正常')

            self.wait_element_is_visible(self.alsp_game,'进入游戏详情页').click()
            if self.wait(MobileBy.XPATH,'//*[@text="爱琳诗篇-新征程"]') and self.wait(MobileBy.ID,'com.smwl.x7market:id/game_detail_gift_tv'):
                text2 = self.wait_element_is_visible(self.details_gift,'获取控件文本').get_text()
                self.logger.info('进入游戏详情页正常')
                return text1,text2
            else:
                self.logger.error('进入游戏详情页异常')
                self.get_page_screenshot()
        else:
            self.logger.error('搜索游戏功能异常')
            self.get_page_screenshot()

    # 详情页下载功能
    def details_download(self):
        self.wait_element_is_visible(self.details_download_btn_loc, '点击下载').click()
        try:
            # if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
            if self.get_toast_msg() == '已添加到下载管理中':
                toast = self.wait_element_is_visible(self.toast_title,'捕获toast文本').get_text()
                self.logger.info('已添加到下载管理中')
                return toast

            elif self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.wait_element_is_visible(self.confirm_btn_loc, '点击确定').click()
                self.logger.info('流量提醒弹窗正常')
                try:
                    # if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                    if self.get_toast_msg() == '已添加到下载管理中':
                        toast = self.wait_element_is_visible(self.toast_title,'捕获toast文本内容').get_text()
                        self.logger.info('已添加到下载管理中')
                        return toast
                    else:
                        self.logger.error('下载toast获取失败')
                        self.get_page_screenshot()
                except Exception as e:
                    self.logger.error('下载功能异常')
                    self.get_page_screenshot()
                    raise e

            else:
                self.logger.error('没有捕获到页面上的元素')
                self.get_page_screenshot()

        except Exception as e:
            self.logger.error('下载功能异常')
            self.get_page_screenshot()
            raise e



    # 个人中心下载功能
    def center_download(self):
        self.wait_element_is_visible(self.center_download_btn_loc,'点击下载').click()
        try:
            if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                toast = self.wait_element_is_visible(self.toast_title, '捕获toast文本内容').get_text()
                self.logger.info('已添加到下载管理中')
                return toast

            elif self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.wait_element_is_visible(self.confirm_btn_loc, '点击确定').click()
                self.logger.info('流量提醒弹窗正常')
                try:
                    if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                        toast = self.wait_element_is_visible(self.toast_title, '捕获toast文本内容').get_text()
                        self.logger.info('已添加到下载管理中')
                        return toast
                    else:
                        self.logger.error('下载toast获取失败')
                        self.get_page_screenshot()
                except Exception as e:
                    self.logger.error('下载功能异常')
                    self.get_page_screenshot()
                    raise e

            else:
                self.logger.error('没有捕获到页面上的元素')
                self.get_page_screenshot()

        except Exception as e:
            self.logger.error('下载功能异常')
            self.get_page_screenshot()
            raise e

    def emption_search(self):  # 进入角色信息列表
        if self.wait(MobileBy.XPATH, '//*[@text="请输入游戏名"]'):
            self.wait_element_is_visible(self.search_game, '搜索游戏').send_keys('爱琳诗篇')
            self.wait_element_is_visible(self.search_btn_loc, '点击搜索').click()
            text1 = self.wait_element_is_visible(self.alsp_game, '获取搜素结果文本').get_text()
            self.logger.info('搜索游戏小号功能正常')
            self.wait_element_is_visible(self.alsp_game, '进入角色信息列表').click()

            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/record_of_transaction_tv'):
                text2 = self.wait_element_is_visible(self.transaction_record_btn_loc, '获取控件文本').get_text()
                self.logger.info('角色信息列表正常')
                return text1, text2
            else:
                self.logger.error('角色信息列表异常')
                self.get_page_screenshot()
        else:
            self.logger.error('搜索游戏小号功能异常')
            self.get_page_screenshot()

    # 点击售价80的角色详情页
    def screen80(self):
        self.wait_element_is_visible(self.money_title, '进入角色信息详情页').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/title_right_forRule_tv'):
            self.logger.info('角色信息详情页正常')
        else:
            self.logger.error('角色信息详情页异常')
            self.get_page_screenshot()

    # 角色信息详情页页下载功能
    def roles_download(self):
        self.wait_element_is_visible(self.roles_download_btn_loc,'点击下载按钮').click()
        try:
            if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                toast = self.wait_element_is_visible(self.toast_title, '捕获toast文本内容').get_text()
                self.logger.info('已添加到下载管理中')
                return toast

            elif self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.wait_element_is_visible(self.confirm_btn_loc, '点击确定').click()
                self.logger.info('流量提醒弹窗正常')
                try:
                    if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                        toast = self.wait_element_is_visible(self.toast_title, '捕获toast文本内容').get_text()
                        self.logger.info('已添加到下载管理中')
                        return toast
                    else:
                        self.logger.error('下载toast获取失败')
                        self.get_page_screenshot()
                except Exception as e:
                    self.logger.error('下载功能异常')
                    self.get_page_screenshot()
                    raise e

            else:
                self.logger.error('没有捕获到页面上的元素')
                self.get_page_screenshot()

        except Exception as e:
            self.logger.error('下载功能异常')
            self.get_page_screenshot()
            raise e

    # 查看游戏下载情况
    def download_result(self):
        if self.wait(MobileBy.XPATH,'//*[@text="demoandroid"]'):
            text = self.wait_element_is_visible(self.install_btn_loc,'获取按钮控件文本').get_text()
            self.logger.info('游戏正在下载/已下载完成')
            return text
        else:
            self.logger.error('游戏安装失败')
            self.get_page_screenshot()

    # 取消下载游戏
    def cancer_download(self):
        if self.wait(MobileBy.XPATH,'//android.view.ViewGroup[1]/android.widget.LinearLayout'):
            self.wait_element_is_visible(self.download_operation_btn_loc,'点击下载操作管理').click()
            self.logger.info('游戏正在下载/已下载完成')
            if self.wait(MobileBy.XPATH, '//*[@text="取消下载"]'):
                text = self.wait_element_is_visible(self.cancel_download_btn_loc, '获取按钮控件文本').get_text()
                self.wait_element_is_visible(self.cancel_download_btn_loc, '点击取消下载').click()
                self.wait_element_is_visible(self.confirm_cancel_btn_loc, '点击确认取消').click()
                self.logger.info('取消下载成功')
                return text
            else:
                self.logger.error('取消下载失败')
                self.get_page_screenshot()
        else:
            self.logger.error('游戏已安装/未添加下载列表')
            self.get_page_screenshot()


if __name__ == '__main__':
    from appium import webdriver
    from appium.webdriver.common.mobileby import MobileBy
    from common.base_case import BaseCase
    from page_objects.game_page import GamePage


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
    page = GamePage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('游戏')
    page.enter_searchgame_page()
    dp = DownloadPage(driver)
    dp.search()
    dp.details_download()
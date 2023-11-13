# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: download_install.py
# @Author:hejunrong
# @Time : 2023/10/17 9:52

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class DownloadInstall(AppBasePage, BaseCase):
    name = '下载安装'

    # 顶部游戏详情页导航栏
    details_loc = (MobileBy.XPATH,'//android.widget.HorizontalScrollView/android.widget.LinearLayout/android.widget.TextView[1]')

    # 详情页下载按钮
    details_download_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/game_detail_download_tv')

    # 角色详情页下载按钮
    role_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_download_state_tv')

    # 个人中心下载按钮
    center_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/mine_download_tv')

    # 下载安装按钮
    install_btn_loc = (MobileBy.XPATH, '//android.view.ViewGroup[1]/android.widget.TextView[4]')

    # 下载操作按钮
    download_operation_btn_loc = (MobileBy.XPATH, '//android.view.ViewGroup[1]/android.widget.LinearLayout')

    # 取消下载按钮
    cancel_download_btn_loc = (MobileBy.XPATH, '//*[@text="取消下载"]')

    # 确认取消按钮
    confirm_cancel_btn_loc = (MobileBy.XPATH, '//*[@text="确认取消"]')

    # 继续安装
    continue_install = (MobileBy.ID, 'com.huawei.appmarket:id/hidden_card_install_button_continue')

    # 安装成功icon
    installed_success_icon = (MobileBy.ID, 'com.huawei.appmarket:id/install_confirm_status_left_icon')

    # 安装成功text
    installed_success_text = (MobileBy.ID, 'com.huawei.appmarket:id/install_confirm_normal_loading_text')

    # 确定按钮
    confirm_btn_loc = (MobileBy.XPATH,'//*[@text="确定"]')


    def details_download(self):
        """
        详情页下载功能
        :param btn_loc:
        :return:
        """
        self.wait_element_is_visible(self.details_download_btn_loc, '点击下载').click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('流量提醒弹窗正常')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                return self.get_toast_msg()
            else:
                self.logger.error('小7温馨提示未出现')
                raise e


    def role_download(self):
        """
        角色详情页下载功能
        :param btn_loc:
        :return:
        """
        self.wait_element_is_visible(self.role_download_btn_loc,'点击下载按钮').click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('流量提醒弹窗正常')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                return self.get_toast_msg()
            else:
                self.logger.error('小7温馨提示未出现')
                raise e


    def center_download(self):
        """
        个人中心下载功能
        :return:
        """
        self.wait_element_is_visible(self.center_download_btn_loc,'点击下载').click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('流量提醒弹窗正常')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                return self.get_toast_msg()
            else:
                self.logger.error('小7温馨提示未出现')
                raise e


    def game_install(self):
        """
        游戏安装
        :return:
        """
        self.delay(30)
        self.wait_element_is_visible(self.continue_install,'继续安装').click()
        try:
            self.delay(30)
            if self.wait(MobileBy.ID, 'com.huawei.appmarket:id/install_confirm_status_left_icon'):
                text = self.wait_element_is_visible(self.installed_success_text,'获取控件文本').get_text()
                self.logger.info('安装成功')
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('安装失败')
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def download_result(self):
        """
        查看游戏下载情况
        :return:
        """
        if self.wait(MobileBy.XPATH, '//*[@text="demoandroid"]'):
            text = self.wait_element_is_visible(self.install_btn_loc, '获取按钮控件文本').get_text()
            self.logger.info('游戏正在下载/已下载完成')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('游戏安装失败')


    def cancer_download(self):
        """
        取消下载游戏
        :return:
        """
        if self.wait(MobileBy.XPATH, '//android.view.ViewGroup[1]/android.widget.LinearLayout'):
            self.wait_element_is_visible(self.download_operation_btn_loc, '点击下载操作管理').click()
            self.logger.info('游戏正在下载/已下载完成')
            if self.wait(MobileBy.XPATH, '//*[@text="取消下载"]'):
                text = self.wait_element_is_visible(self.cancel_download_btn_loc, '获取按钮控件文本').get_text()
                self.wait_element_is_visible(self.cancel_download_btn_loc, '点击取消下载').click()
                self.wait_element_is_visible(self.confirm_cancel_btn_loc, '点击确认取消').click()
                self.logger.info('取消下载成功')
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('取消下载失败')
        else:
            self.get_page_screenshot()
            self.logger.error('游戏已安装/未添加下载列表')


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
    page = GamePage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('游戏')
    page.enter_search_page('demoandroid')
    page.enter_details_page()
    dp = DownloadInstall(driver)
    dp.details_download()
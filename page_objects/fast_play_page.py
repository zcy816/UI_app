# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: fast_play_page.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:19

import subprocess
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.download_install import DownloadInstall


class FastPlayPage(AppBasePage, BaseCase):
    name = '快玩功能'

    # 我的按钮
    my_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我的")')

    # 双开按钮
    start_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/mine_quick_play_tv").instance(0)')
    start_btn_loc2 = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/mine_quick_play_tv").instance(1)')

    # 关闭导航
    close_guide_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_new_people_guide_back_iv')

    # 确定按钮
    confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    # 取消按钮
    cancel_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_cancel_btn')

    # 弹窗启动游戏
    popup_start_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_load_complete_launch_game_tv')

    # 启动游戏名称
    start_game_name = (MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_load_complete_game_name_tv')

    # 关闭启动弹窗
    close_start_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_load_complete_close_iv')

    # 卸载
    uninstall_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/unload_ll')

    # 确认添加/卸载/清除
    confirm_add_loc = (MobileBy.ID, 'com.smwl.x7market:id/sure_tv')

    # 双开功能文本
    double_open_title = (MobileBy.ID, 'com.smwl.x7market:id/x7_double_opening_tv')

    # 安装按钮
    install_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/quick_play_download_bar')

    # 下载列表
    download_list_loc = (MobileBy.ID, 'com.smwl.x7market:id/download_iv')

    # 更多按钮
    more_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/more_operation_ll").instance(0)')

    # 取消下载
    cancel_download_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("取消下载")')

    # 确认取消
    confirm_cancel_loc = (MobileBy.ID, 'com.smwl.x7market:id/sure_tv')

    def install_initiator(self, bit, timeout=30):
        """
        安装快玩启动器
        :param bit: 32/64
        :param timeout: 等待时间
        :return:
        """
        if bit == 'auxiliary64bit':
            self.wait_element_is_visible(self.start_btn_loc, '64位游戏双开').click()
        elif bit == 'auxiliary':
            self.wait_element_is_visible(self.start_btn_loc2, '32位游戏双开').click()
        else:
            self.get_page_screenshot()
            self.logger.error('传参错误')
        # 卸载快玩启动器
        device_id = self.get_device_id()
        subprocess.Popen(f"adb -s {device_id} shell pm uninstall com.smwl.{bit}", shell=True, stdout=subprocess.PIPE)
        if bit == 'auxiliary64bit':
            self.wait_element_is_visible(self.start_btn_loc, '64位游戏双开').click()
        elif bit == 'auxiliary':
            self.wait_element_is_visible(self.start_btn_loc2, '32位游戏双开').click()
        else:
            self.get_page_screenshot()
            self.logger.error('传参错误')
        # 下载快玩启动器
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("温馨提示")', timeout):
            self.wait_element_is_visible(self.install_btn_loc, '安装启动器').click()
        else:
            self.get_page_screenshot()
            self.logger.error('未弹出启动器下载弹窗')
        # 等待下载安装完成
        down = DownloadInstall(self.driver)
        down.app_install(10)

    def start_game(self):
        """
        列表启动快玩游戏
        :return:
        """
        try:
            self.wait_element_is_visible(self.start_btn_loc, '双开').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_new_people_guide_next_tv'):
                self.wait_element_is_visible(self.close_guide_loc, '关闭导航').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv', 10):
                self.delay(1)
                self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
            self.system_allow_permission()
            self.delay(5)
            text = self.get_current_package()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def start_popup(self):
        """
        弹窗启动快玩游戏
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_load_complete_title_tv', 30):
                text = self.wait_element_is_visible(self.start_game_name, '获取控件文本').get_text()
                self.wait_element_is_visible(self.popup_start_loc, '启动').click()
                self.system_allow_permission()
                self.delay(5)
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('未弹出游戏加载完成弹窗')
                return None
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def close_popup(self):
        """
        关闭快玩启动弹窗
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_load_complete_title_tv'):
                self.wait_element_is_visible(self.close_start_loc, '关闭启动弹窗').click()
            self.wait_element_is_visible(self.my_btn_loc, '我的').click()
            self.delay(1)
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def start_card(self):
        """
        启动快玩游戏
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/more_operation_iv'):
                self.wait_element_is_visible(self.start_btn_loc, '启动').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn', 5):
                    self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
                    self.delay(1)
                    self.system_allow_permission()
                    text = self.get_current_package()
                    return text
                else:
                    self.system_allow_permission()
                    if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn', 5):
                        self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
                        self.delay(1)
                    text = self.get_current_package()
                    return text
            else:
                self.get_page_screenshot()
                self.logger.error('不存在已安装快玩游戏')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def uninstall_fastgame(self):
        """
        卸载已下载的快玩游戏
        :return:
        """
        self.wait_element_is_visible(self.my_btn_loc, '我的').click()
        self.wait_element_is_visible(self.download_list_loc, '下载列表').click()
        max_attempts = 3  # 最大尝试次数
        attempts = 0

        while attempts < max_attempts:
            try:
                if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/more_operation_ll").instance(0)'):
                    self.wait_element_is_visible(self.more_btn_loc, '更多操作').click()
                    self.wait_element_is_visible(self.cancel_download_loc, '取消下载').click()
                    self.wait_element_is_visible(self.confirm_cancel_loc, '确认取消').click()
                else:
                    self.logger.info('不存在需要卸载的快玩游戏')
                    break
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error(f'卸载快玩游戏异常: {e}')
                raise e
            attempts += 1
            self.delay(1)

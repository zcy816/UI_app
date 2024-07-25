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

    # 选择游戏
    select_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_select_game_tv')

    # 搜索输入框
    search_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/quick_play_game_search_content_et')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/quick_play_game_search_tv')

    # 关闭搜索
    close_search_loc = (MobileBy.ID, 'com.smwl.x7market:id/quick_play_game_search_close_iv')

    # 启动按钮
    start_btn_loc = (MobileBy.XPATH, '(//android.widget.TextView[@text="启动"])[1]')

    # 不支持按钮
    nonsupport_btn_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/search_result_quick_play_launch_tv" and @text="不支持"])[1]')

    # 添加桌面标题文本
    add_title_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv')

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

    # 暂停加载/继续加载
    loading_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_launch_state_tip_tv')

    # 后台加载
    background_loading_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_launch_background_load_ll')

    # 更多操作
    more_operate_loc = (MobileBy.ID, 'com.smwl.x7market:id/more_operation_iv')

    # 卸载
    uninstall_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/unload_ll')

    # 确认添加/卸载/清除
    confirm_add_loc = (MobileBy.ID, 'com.smwl.x7market:id/sure_tv')

    # 双开功能文本
    double_open_title = (MobileBy.ID, 'com.smwl.x7market:id/x7_double_opening_tv')

    # 下载按钮
    download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/quick_play_download_bar')

    # 允许
    allow_btn_loc = (MobileBy.ID, 'android:id/button1')

    def search_fastgame(self, game_name):
        """
        搜索快玩游戏
        :param game_name:
        :return:
        """
        self.wait_element_is_visible(self.select_game_loc, "选择游戏").click()
        self.wait_element_is_visible(self.search_input_loc, "输入游戏名").send_keys(game_name)
        self.wait_element_is_visible(self.search_btn_loc, "搜索").click()
        self.delay(3)

    def start_nonsupport(self):
        """
        启动不支持的快玩游戏
        :return:
        toast:该游戏暂不支持双开
        """
        self.wait_element_is_visible(self.nonsupport_btn_loc, '不支持').click()
        toast = self.get_toast_msg()
        self.wait_element_is_visible(self.close_search_loc, '关闭搜索').click()
        return toast

    def install_initiator(self, bit, timeout=30):
        """
        安装快玩启动器
        :param bit: 32/64
        :param timeout: 等待时间
        :return:
        """
        brand = self.get_phone_brand()
        if brand == 'huawei':
            self.logger.info('鸿蒙系统脚本不支持安装功能')
            self.wait_element_is_visible(self.start_btn_loc, '启动').click()
        else:
            # 卸载快玩启动器
            subprocess.Popen(f"adb shell pm uninstall com.smwl.{bit}", shell=True, stdout=subprocess.PIPE)
            self.wait_element_is_visible(self.start_btn_loc, '启动').click()
            # 下载快玩启动器
            if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="温馨提示"]'):
                self.wait_element_is_visible(self.download_btn_loc, '下载启动器').click()
            else:
                self.get_page_screenshot()
                self.logger.error('未弹出启动器下载弹窗')
            # 等待下载安装完成
            down = DownloadInstall(self.driver)
            down.app_install(10)
            self.delay(timeout)
        # 启动快玩游戏
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn'):
                self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
                self.system_allow_permission()
                self.delay(1)
                text = self.get_current_package()
                return text
            else:
                self.system_allow_permission()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn'):
                    self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
                    self.system_allow_permission()
                self.delay(1)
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
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def start_card(self):
        """
        卡片页启动快玩游戏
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
        卸载已安装的快玩游戏
        :return:
        """
        try:
            while True:
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/x7_double_opening_tv'):
                    break
                else:
                    self.wait_element_is_visible(self.more_operate_loc, '更多操作').click()
                    self.wait_element_is_visible(self.uninstall_btn_loc, '卸载游戏').click()
                    self.wait_element_is_visible(self.confirm_add_loc, '确认').click()
                    self.delay(3)
            text = self.wait_element_is_visible(self.double_open_title, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

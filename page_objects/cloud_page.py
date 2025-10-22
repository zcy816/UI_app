# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: cloud_page.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:19

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage

class CloudPage(AppBasePage, BaseCase):
    name = '云玩功能'

    # 取消按钮
    cancel_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("取消")')

    # 云试玩
    cloud_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_cloud_try_tv')

    # 挂机中
    onhook_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("挂机中")')

    # 云试玩悬浮球
    cloud_floating_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_floating_hide_view')

    # 退出云玩
    exit_cloud_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_game_floating_exit_text_tv')

    # 退出按钮
    exit_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_basics_ensure_tv')

    # 启动游戏
    start_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("点击此处选择游戏云挂机")')

    # 搜索输入框
    search_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_on_hook_game_search_content_et')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_on_hook_game_search_tv')

    # 关闭搜索按钮
    close_search_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_on_hook_game_search_close_iv')

    # 云挂机按钮
    cloud_onhook_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/search_result_cloud_on_hook_tv").instance(0)')

    # 清晰度
    definition_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_game_floating_definition_text_tv')

    # 返回
    back_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_game_floating_exit_fl')

    # 确定
    confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/confirm_action')

    # 云挂机截图
    cloud_onhook_frame = (MobileBy.ID, 'com.smwl.x7market:id/item_cloud_on_hook_device_background_iv')

    # 暂不重启
    not_restart_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/btn_cancel')

    # 退出挂机
    exit_cloud_onhook_loc = (MobileBy.ID, 'com.smwl.x7market:id/item_cloud_on_hook_quit_ll')

    def close_idle_cloud(self):
        """
        关闭云挂机闲置提醒弹窗
        :return:
        """
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("云挂机闲置提醒")'):
            self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()

    def cloud_game_interception(self):
        """
        云试玩拦截
        :return:
        """
        self.wait_element_is_visible(self.cloud_game_loc, '云试玩').click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def enter_cloud_game(self):
        """
        进入云试玩
        :return:
        """
        self.wait_element_is_visible(self.cloud_game_loc, '云试玩').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/cloud_game_floating_definition_text_tv', 10):
            self.wait_element_is_visible(self.definition_btn_loc, '清晰度').click()
            text = self.wait_element_is_visible(self.exit_cloud_loc, '退出').get_text()
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('云试玩异常')
            return None

    def exit_cloud_game(self):
        """
        退出云试玩
        :return:
        """
        self.wait_element_is_visible(self.exit_cloud_loc, '退出').click()
        self.wait_element_is_visible(self.exit_btn_loc, '确认').click()

    def search_cloud_onhook(self, game_name):
        """
        搜索云挂机游戏
        :param:game_name
        :return:
        """
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("闲置中")'):
                self.wait_element_is_visible(self.start_btn_loc, "启动游戏").click()
                self.delay(1)
                self.wait_element_is_visible(self.search_input_loc, "输入游戏名").send_keys(game_name)
                self.wait_element_is_visible(self.search_btn_loc, "搜索").click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/search_result_cloud_on_hook_tv', 10):
                    self.logger.info('搜索成功')
                else:
                    self.get_page_screenshot()
                    self.logger.error('搜索失败')
            else:
                self.get_page_screenshot()
                self.logger.error('无设备/设备未处于挂机中状态')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def firing_support(self):
        """
        启动未挂机的游戏
        :return:
        """
        self.wait_element_is_visible(self.cloud_onhook_loc, '云挂机按钮').click()
        self.wait_element_is_visible(self.back_btn_loc, '返回按钮').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_Title', 3):
            self.wait_element_is_visible(self.not_restart_btn_loc, '暂不重启').click()
        text = self.wait_element_is_visible(self.confirm_btn_loc, '确定').get_text()
        return text

    def firing_nonsupport(self):
        """
        启动不支持云挂机的游戏
        :return:
        toast:当前游戏暂时不支持云挂机
        """
        self.wait_element_is_visible(self.cloud_onhook_loc, '云挂机按钮').click()
        self.wait_element_is_visible(self.close_search_loc, '关闭搜索').click()

    def firing_onhook(self):
        """
        启动挂机中的游戏
        :return:
        """
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("挂机中")'):
                self.wait_element_is_visible(self.cloud_onhook_frame, '云挂机截图').click()
                self.wait_element_is_visible(self.back_btn_loc, '返回按钮').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_Title', 3):
                    self.wait_element_is_visible(self.not_restart_btn_loc, '暂不重启').click()
            else:
                self.logger.error('无设备/设备未处于挂机中状态')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def back_to_cloud_onhook(self):
        """
        返回云挂机卡片
        :return:
        """
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("返回APP")'):
            self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
            self.delay(1)
            text = self.wait_element_is_visible(self.onhook_btn_loc, '挂机中').get_text()
            return text
        elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("挂机中")'):
            self.logger.info('返回APP弹窗已开启不再提醒弹出')
            text = self.wait_element_is_visible(self.onhook_btn_loc, '挂机中').get_text()
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('云挂机返回异常')
            return None

    def exit_cloud_onhook(self):
        """
        退出云挂机中的游戏
        :return:
        toast:已成功退出挂机
        """
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("挂机中")'):
                self.wait_element_is_visible(self.exit_cloud_onhook_loc, '退出挂机').click()
                self.wait_element_is_visible(self.exit_btn_loc, '确认').click()
            else:
                self.get_page_screenshot()
                self.logger.error('无设备/设备未处于挂机中状态')
        except Exception as e:
            self.get_page_screenshot()
            raise e

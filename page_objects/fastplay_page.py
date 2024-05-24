# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: fastplay_page.py
# @Author:hejunrong
# @Time : 2023/11/6 20:19

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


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
    unsupport_btn_loc = (MobileBy.XPATH,'(//android.widget.TextView[@resource-id="com.smwl.x7market:id/search_result_quick_play_launch_tv" and @text="不支持"])[1]')

    # 添加桌面标题文本
    add_title_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv')

    # 仅在使用中允许
    allow_btn_loc = (MobileBy.ID, 'com.lbe.security.miui:id/permission_allow_foreground_only_button')

    # 允许
    allow_btn_loc2 = (MobileBy.ID, 'android:id/button1')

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

    # 添加桌面
    add_desktop_fastplay = (MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_launch_shortcut_select_icon')

    # 暂停加载/继续加载
    loading_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_launch_state_tip_tv')

    # 后台加载
    background_loading_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_launch_background_load_ll')

    # 更多操作
    more_operate_loc = (MobileBy.ID, 'com.smwl.x7market:id/more_operation_iv')

    # 卸载
    uninstall_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="卸载"]')

    # 确认添加/卸载/清除
    confirm_add_loc = (MobileBy.ID, 'com.smwl.x7market:id/sure_tv')

    # 双开功能text
    double_open_funtion = (MobileBy.ID, 'com.smwl.x7market:id/x7_double_opening_tv')

    def search_fastgame(self, gamename):
        """
        搜索快玩游戏
        :param gamename:
        :return:
        """
        self.wait_element_is_visible(self.select_game_loc, "选择游戏").click()
        self.delay(1)
        self.wait_element_is_visible(self.search_input_loc, "输入游戏名").send_keys(gamename)
        self.wait_element_is_visible(self.search_btn_loc, "搜索").click()
        self.delay(2)

    def start_unsupport(self):
        """
        启动不支持的快玩游戏
        :return:
        toast:该游戏暂不支持双开
        """
        self.wait_element_is_visible(self.unsupport_btn_loc, '不支持').click()
        toast = self.get_toast_msg()
        self.wait_element_is_visible(self.close_search_loc, '关闭搜索').click()
        return toast

    def install_fastgame(self):
        """
        安装快玩游戏
        :return:
        toast:已添加到下载管理中
        """
        self.wait_element_is_visible(self.start_btn_loc, '启动').click()
        try:
            toast = self.get_toast_text()
            self.wait_element_is_visible(self.background_loading_loc, '后台加载').click()
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="小7温馨提示"]'):
                self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
                try:
                    toast = self.get_toast_text()
                    self.wait_element_is_visible(self.background_loading_loc, '后台加载').click()
                    return toast
                except Exception as e:
                    self.get_page_screenshot()
                    self.logger.error('toast定位异常')
                    raise e
            else:
                self.get_page_screenshot()
                self.logger.error('未弹出网络选择弹窗')
                raise e

    def start_popup(self):
        """
        弹窗启动快玩游戏
        :return:
        """
        try:
            if self.long_wait(MobileBy.ID, 'com.smwl.x7market:id/x7_quick_play_load_complete_title_tv'):
                text = self.wait_element_is_visible(self.start_game_name, '获取控件文本').get_text()
                self.wait_element_is_visible(self.popup_start_loc, '启动').click()
                if self.wait(MobileBy.ID, 'com.lbe.security.miui:id/permission_group_title'):
                    self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                elif self.wait(MobileBy.ID, 'com.miui.securitycenter:id/event_title'):
                    self.wait_element_is_visible(self.allow_btn_loc2, '允许').click()
                    self.wait_element_is_visible(self.allow_btn_loc2, '允许').click()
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
                self.wait_element_is_visible(self.add_desktop_fastplay, '添加桌面').click()
                if self.wait(MobileBy.XPATH,'//android.widget.RelativeLayout/android.widget.LinearLayout/android.widget.LinearLayout'):
                    text = self.wait_element_is_visible(self.add_title_loc, '获取控件文本').get_text()
                    self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
                    if self.wait(MobileBy.ID, 'com.lbe.security.miui:id/permission_group_title'):
                        self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                    elif self.wait(MobileBy.ID, 'com.miui.securitycenter:id/event_title'):
                        self.wait_element_is_visible(self.allow_btn_loc2, '允许').click()
                        self.wait_element_is_visible(self.allow_btn_loc2, '允许').click()
                    return text
                else:
                    self.get_page_screenshot()
                    self.logger.error("未弹出添加桌面弹窗")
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
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/more_operation_iv'):
                self.wait_element_is_visible(self.more_operate_loc, '更多操作').click()
                self.wait_element_is_visible(self.uninstall_btn_loc, '卸载游戏').click()
                self.wait_element_is_visible(self.confirm_add_loc, '确认').click()
                self.delay(2)
                text = self.wait_element_is_visible(self.double_open_funtion, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('不存在已安装快玩游戏')
        except Exception as e:
            self.get_page_screenshot()
            raise e

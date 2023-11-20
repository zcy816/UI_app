# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: live_page.py
# @Author:hejunrong
# @Time : 2023/10/30 14:59

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class LivePage(AppBasePage, BaseCase):
    name = '直播页面'


    # 直播分栏画面
    live_frame_loc = (MobileBy.XPATH,'(//android.widget.TextView[@resource-id="com.smwl.x7market:id/living_tv"])[1]')

    # 搜索页icon
    search_live_icon = (MobileBy.ID,'com.smwl.x7market:id/icon_iv')

    # 详情页直播画面
    details_live_loc = (MobileBy.ID,'com.smwl.x7market:id/live_cover_iv')

    # 直播输入框
    live_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_tv')
    live_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_et')

    # 发送
    send_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/live_send_tv')

    # 直播礼物
    live_gift_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_gift_iv')

    # 第二个直播礼物
    second_live_gift = (MobileBy.XPATH,'(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/img_gift"])[2]')

    # 赠送
    give_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/choosed_action_gift_text')

    # 确定
    confirm_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/confirm_action')

    # 直播群聊
    live_group_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_group_iv')

    # 加入群聊
    join_group_loc = (MobileBy.ID,'com.smwl.x7market:id/fan_group_join_tv')

    # 群聊文本
    live_in_group = (MobileBy.ID,'com.smwl.x7market:id/yunXin_messageEdit_editTextMessage_et')

    # 直播设置
    live_settings_loc = (MobileBy.ID,'com.smwl.x7market:id/x7_game_live_setting_iv')

    # 清屏模式
    clear_screen_loc = (MobileBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.smwl.x7market:id/live_setting_clean_view_button"]/android.widget.LinearLayout')

    # 退出清屏
    exit_clear_loc = (MobileBy.XPATH,'//android.widget.TextView[@text="退出清屏"]')

    # 礼物特效
    gift_effect_loc = (MobileBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.smwl.x7market:id/live_setting_gift_special_effect_button"]/android.widget.LinearLayout')

    # 播放设置
    play_setting_loc = (MobileBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.smwl.x7market:id/live_setting_play_setting_button"]/android.widget.LinearLayout')

    # 后台播放
    play_background_loc = (MobileBy.ID,'com.smwl.x7market:id/live_play_background_setting_tv')

    # 后台播放内容
    play_background_content = (MobileBy.ID,'com.smwl.x7market:id/live_play_background_setting_tv')

    # 悬浮窗播放
    play_float_loc = (MobileBy.ID,'com.smwl.x7market:id/live_play_float_setting_tv')

    # 允许
    permission_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/dialog_open_overlay_permission_ensure_btn')

    # 系统悬浮窗权限
    window_btn_loc = (MobileBy.ID,'android:id/switch_widget')

    # 小7手游
    app_name_loc = (MobileBy.ID,'com.android.settings:id/app_name')

    # 送礼确认
    gift_confirm_loc =(MobileBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.smwl.x7market:id/live_setting_gift_confirm_button"]/android.widget.LinearLayout')

    # 送礼确认文本
    gift_confirm_content = (MobileBy.ID,'com.smwl.x7market:id/send_gift_confirm_tv')

    # 清晰度
    definition_btn_loc =(MobileBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.smwl.x7market:id/live_setting_switch_definition_button"]/android.widget.LinearLayout')

    # 清晰度内容
    definition_content_loc = (MobileBy.ID,'com.smwl.x7market:id/live_select_definition_tips_tv')

    # 直播反馈
    live_feedback_loc = (MobileBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.smwl.x7market:id/live_setting_feedback_button"]/android.widget.LinearLayout')

    # 反馈输入框
    feedback_input_loc = (MobileBy.ID,'com.smwl.x7market:id/live_feedback_et')

    # 提交
    commit_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/live_feedback_commit_tv')

    # 直播分享
    share_btn_loc = (MobileBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.smwl.x7market:id/live_setting_share_button"]/android.widget.LinearLayout')

    # 复制链接
    shark_link_loc = (MobileBy.ID,'com.smwl.x7market:id/live_share_link_tv')


    def list_to_live(self):
        """
        直播分栏进入直播
        :return:
        """
        self.wait_element_is_visible(self.live_frame_loc,'点击直播画面').click()
        text = self.wait_element_is_visible(self.live_btn_loc,'获取控件文本').get_text()
        return text


    def search_to_live(self):
        """
        搜索进入直播
        :return:
        """
        self.wait_element_is_visible(self.search_live_icon,'搜索icon').click()
        text = self.wait_element_is_visible(self.live_btn_loc, '获取控件文本').get_text()
        return text


    def details_to_live(self):
        """
        详情页进入直播
        :return:
        """
        self.delay(5)
        self.wait_element_is_visible(self.details_live_loc,'详情页直播画面').click()
        text = self.wait_element_is_visible(self.live_btn_loc, '获取控件文本').get_text()
        return text


    def live_speak(self):
        """
        直播发言
        :return:
        """
        self.wait_element_is_visible(self.live_btn_loc,'点击输入框').click()
        self.wait_element_is_visible(self.live_input_loc,'直播发言').send_keys("这个游戏好玩吗")
        self.wait_element_is_visible(self.send_btn_loc,'发送').click()


    def live_gift(self):
        """
        直播送礼
        :return:
        toast:xxx赠送成功
        """
        self.wait_element_is_visible(self.live_gift_loc, '直播送礼').click()
        self.wait_element_is_visible(self.second_live_gift, '选择礼物').click()
        self.wait_element_is_visible(self.give_btn_loc, '赠送').click()
        self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()


    def live_group(self):
        """
        直播入群
        :return:
        """
        self.wait_element_is_visible(self.live_group_loc,'直播群聊').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/fan_group_join_tip_tv'):
            self.wait_element_is_visible(self.join_group_loc, '加入群聊').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.live_in_group, '获取控件文本').get_text()
            return text
        else:
            self.logger.info("已加入群聊")


    def clear_screen(self):
        """
        清屏模式
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
        self.wait_element_is_visible(self.clear_screen_loc, '清屏模式').click()
        text = self.wait_element_is_visible(self.exit_clear_loc, '获取控件文本').get_text()
        return text


    def gift_effect(self):
        """
        礼物特效
        :return:
        toast:已关闭礼物特效
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
        self.wait_element_is_visible(self.gift_effect_loc, '关闭礼物特效').click()
        self.wait_element_is_visible(self.gift_effect_loc, '打开礼物特效').click()


    def play_background(self):
        """
        后台播放
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
        self.wait_element_is_visible(self.play_setting_loc, '播放设置').click()
        self.wait_element_is_visible(self.play_background_loc, '关闭后台播放').click()
        text = self.wait_element_is_visible(self.play_background_content, '获取控件文本').get_text()
        return text


    def play_float(self):
        """
        悬浮窗播放
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
        self.wait_element_is_visible(self.play_setting_loc, '播放设置').click()
        self.wait_element_is_visible(self.play_float_loc, '开启悬浮窗播放').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/dialog_open_overlay_permission_title_tv'):
            self.wait_element_is_visible(self.permission_btn_loc, '开启').click()
            self.wait_element_is_visible(self.window_btn_loc, '允许').click()
            self.wait_element_is_visible(self.window_btn_loc, '拒绝').click()
            text = self.wait_element_is_visible(self.app_name_loc, '获取控件文本').get_text()
            return text

        else:
            self.logger.info('已开启系统悬浮窗权限')


    def gift_confirm(self):
        """
        送礼确认
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
        self.wait_element_is_visible(self.gift_confirm_loc, '送礼确认').click()
        text = self.wait_element_is_visible(self.gift_confirm_content, '获取控件文本').get_text()
        return text

    def definition(self):
        """
        清晰度
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
        self.wait_element_is_visible(self.definition_btn_loc, '清晰度').click()
        text = self.wait_element_is_visible(self.definition_content_loc, '获取控件文本').get_text()
        return text


    def live_feedback(self):
        """
        直播反馈
        :return:
        toast:感谢您的反馈
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
        self.wait_element_is_visible(self.live_feedback_loc, '直播反馈').click()
        self.wait_element_is_visible(self.feedback_input_loc, '输入内容').send_keys("测试测试测试")
        self.wait_element_is_visible(self.commit_btn_loc, '提交').click()


    def live_share(self):
        """
        直播分享
        :return:
        toast:链接已复制手机剪切板~
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
        self.wait_element_is_visible(self.share_btn_loc, '直播分享').click()
        self.wait_element_is_visible(self.shark_link_loc, '复制链接').click()
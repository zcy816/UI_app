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
from page_objects.Game_page import GamePage

class LivePage(AppBasePage, BaseCase):
    name = '直播页面'


    # 直播输入框
    live_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_tv')

    # 键盘输入框
    live_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_et')

    # 发送
    send_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/live_send_tv')

    # 违规发言icon
    alert_message_loc = (MobileBy.ID,'com.smwl.x7market:id/message_item_alert')

    # 收起底部
    retract_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/game_live_clean_cl')

    # 直播礼物
    live_gift_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_gift_iv')

    # 第一个直播礼物
    first_live_gift = (MobileBy.XPATH,'(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/img_gift"])[1]')

    # 第二个直播礼物
    second_live_gift = (MobileBy.XPATH,'(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/img_gift"])[2]')

    # 赠送
    give_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/choosed_action_gift_text')

    # 确定
    confirm_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/confirm_action')

    # 支付密码
    password_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/smallhao_alertdialog_tv_message')

    # 确认支付
    ensure_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/alertdialog_btn_ensure')

    # 直播群聊
    live_group_loc = (MobileBy.ID,'com.smwl.x7market:id/live_bottom_group_iv')

    # 加入群聊
    join_group_loc = (MobileBy.ID,'com.smwl.x7market:id/fan_group_join_tv')

    # 群聊更多
    more_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/toolbar_right_iv')

    # 退出群聊
    exit_group_loc = (MobileBy.ID,'com.smwl.x7market:id/team_member_teamState_btn')

    # 确定退出
    confirm_exit_loc = (MobileBy.ID,'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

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
    float_window_loc = (MobileBy.ID,'com.smwl.x7market:id/live_play_float_setting_tv')

    # 开启
    open_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/dialog_open_overlay_permission_ensure_btn')

    # 暂不开启
    cancel_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/dialog_open_overlay_permission_cancel_btn')

    gift_confirm_loc = (MobileBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.smwl.x7market:id/live_setting_gift_confirm_button"]/android.widget.LinearLayout')

    # 送礼确认文本
    gift_confirm_content = (MobileBy.ID, 'com.smwl.x7market:id/send_gift_confirm_tv')

    # 清晰度
    definition_btn_loc =(MobileBy.XPATH,'//android.widget.LinearLayout[@resource-id="com.smwl.x7market:id/live_setting_switch_definition_button"]/android.widget.LinearLayout')

    # 清晰度内容
    definition_content_loc = (MobileBy.ID,'com.smwl.x7market:id/live_select_definition_tips_tv')

    # 原画
    definition_original_loc = (MobileBy.ID,'com.smwl.x7market:id/live_select_definition_original_tv')

    # 标清
    definition_standard_loc = (MobileBy.ID,'com.smwl.x7market:id/live_select_definition_standard_tv')

    # 流畅
    definition_fluent_loc = (MobileBy.ID,'com.smwl.x7market:id/live_select_definition_fluent_tv')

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


    def live_speak(self):
        """
        直播发言
        :return:
        """
        self.wait_element_is_visible(self.live_btn_loc,'点击输入框').click()
        self.wait_element_is_visible(self.live_input_loc,'直播发言').send_keys("共产党")
        self.wait_element_is_visible(self.send_btn_loc,'发送').click()
        self.wait_element_is_visible(self.retract_btn_loc,'收起底部键盘').click()


    def alert_message(self):
        """
        判断是否发言违规
        :return:
        """
        try:
            if self.wait(MobileBy.ID,'com.smwl.x7market:id/message_item_alert'):
                return True
            else:
                return False
        except Exception as e:
            raise e


    def live_gift(self):
        """
        直播送礼
        :return:
        """
        self.wait_element_is_visible(self.live_gift_loc, '直播送礼').click()
        self.wait_element_is_visible(self.give_btn_loc, '赠送').click()


    def gift_fail(self):
        """
        送礼失败
        :return:
        toast:支付密码有误
        """
        self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
        try:
            if self.wait(MobileBy.ID,'com.smwl.x7market:id/smallhao_alertdialog_tv_title'):
                self.wait_element_is_visible(self.password_btn_loc,'输入支付密码').send_keys('123456')
                self.wait_element_is_visible(self.ensure_btn_loc,'确认支付').click()
            else:
                pass
        except Exception as e:
            raise e


    def gift_success(self):
        """
        送礼成功
        :return:
        toast:XXX赠送成功
        """
        self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
        try:
            if self.wait(MobileBy.ID,'com.smwl.x7market:id/smallhao_alertdialog_tv_title'):
                self.wait_element_is_visible(self.password_btn_loc,'输入支付密码').send_keys('123123')
                self.wait_element_is_visible(self.ensure_btn_loc,'确认支付').click()
            else:
                pass
        except Exception as e:
            raise e


    def live_group(self):
        """
        直播入群
        :return:
        """
        self.wait_element_is_visible(self.live_group_loc,'直播群聊').click()


        if self.wait(MobileBy.ID,'com.smwl.x7market:id/fan_group_join_tip_tv'):
            self.wait_element_is_visible(self.join_group_loc, '加入群聊').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_open_overlay_permission_title_tv'):
                self.wait_element_is_visible(self.cancel_btn_loc, '暂不开启').click()
            else:
                pass
            self.delay(2)
            text = self.wait_element_is_visible(self.live_in_group, '获取控件文本').get_text()
            return text
        else:
            self.logger.info("已加入群聊")


    def exit_group(self):
        """
        退出群聊
        :return:
        toast:您已退群
        """
        self.wait_element_is_visible(self.more_btn_loc).click()
        self.wait_element_is_visible(self.exit_group_loc).click()
        self.wait_element_is_visible(self.confirm_exit_loc).click()


    def clear_screen(self):
        """
        清屏模式
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播更多').click()
        self.wait_element_is_visible(self.clear_screen_loc, '清屏模式').click()
        text = self.wait_element_is_visible(self.exit_clear_loc, '获取控件文本').get_text()
        self.wait_element_is_visible(self.exit_clear_loc, '退出清屏').click()
        return text


    def gift_effect(self):
        """
        礼物特效
        :return:
        toast:已关闭礼物特效
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播更多').click()
        self.wait_element_is_visible(self.gift_effect_loc, '关闭礼物特效').click()


    def play_background(self):
        """
        后台播放
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播更多').click()
        self.wait_element_is_visible(self.play_setting_loc, '播放设置').click()
        self.wait_element_is_visible(self.play_background_loc, '关闭后台播放').click()
        self.wait_element_is_visible(self.play_background_loc, '打开后台播放').click()
        text = self.wait_element_is_visible(self.play_background_content, '获取控件文本').get_text()
        return text


    def floating_window(self):
        """
        悬浮窗播放弹窗
        :return:
        """
        self.wait_element_is_visible(self.float_window_loc, '悬浮窗播放').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/dialog_open_overlay_permission_title_tv'):
            text = self.wait_element_is_visible(self.open_btn_loc, '获取控件文本').get_text()
            self.wait_element_is_visible(self.cancel_btn_loc,'暂不开启').click()
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('不存在悬浮播放弹窗')


    def gift_confirm(self):
        """
        送礼确认
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播更多').click()
        self.wait_element_is_visible(self.gift_confirm_loc, '送礼确认').click()
        self.wait_element_is_visible(self.gift_confirm_content, '关闭送礼确认').click()
        self.wait_element_is_visible(self.gift_confirm_content, '打开送礼确认').click()
        text = self.wait_element_is_visible(self.gift_confirm_content, '获取控件文本').get_text()
        return text


    def live_definition(self):
        """
        直播清晰度
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播更多').click()
        self.wait_element_is_visible(self.definition_btn_loc, '清晰度').click()

    def standard_definition(self):
        """
        清晰度_标清
        :return:
        toast:已切换为标清
        """
        self.wait_element_is_visible(self.definition_standard_loc,'标清').click()

    def fluent_definition(self):
        """
        清晰度_流畅
        :return:
        toast:已切换为流畅
        """
        self.wait_element_is_visible(self.definition_fluent_loc,'流畅').click()

    def original_definition(self):
        """
        清晰度_原画
        :return:
        toast:已切换为原画
        """
        self.wait_element_is_visible(self.definition_original_loc,'原画').click()


    def live_feedback_f(self):
        """
        反馈失败
        :return:
        toast:请输入六个字以上的问题描述。
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播更多').click()
        self.wait_element_is_visible(self.live_feedback_loc, '直播反馈').click()
        self.wait_element_is_visible(self.commit_btn_loc, '提交').click()


    def live_feedback_s(self):
        """
        反馈成功
        :return:
        toast:感谢您的反馈
        """
        self.wait_element_is_visible(self.feedback_input_loc, '输入框').click()
        self.wait_element_is_visible(self.feedback_input_loc, '输入内容').send_keys("测试测试测试")
        self.wait_element_is_visible(self.commit_btn_loc, '提交').click()


    def live_share(self):
        """
        直播分享
        :return:
        toast:链接已复制手机剪切板~
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播更多').click()
        self.wait_element_is_visible(self.share_btn_loc, '直播分享').click()
        self.wait_element_is_visible(self.shark_link_loc, '复制链接').click()


if __name__ == '__main__':
    desird_caps = {
        "platformName": "Android",
        "deviceName": "5596f2",
        "appPackage": "com.smwl.x7market",
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        # 不清理缓存数据
        'noReset': True
        }

    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    page = NavigationPage(driver)
    page.switch_navigation('游戏')
    gp = GamePage(driver)
    gp.click_live_column()
    lp = LivePage(driver)
    lp.live_definition()
    lp.standard_definition()
    lp.fluent_definition()
    lp.original_definition()
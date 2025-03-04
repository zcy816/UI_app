# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: live_page.py
# @Author: Test-hejunrong
# @Time: 2023/10/30 14:59

import random
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.Game_page import GamePage
from page_objects.base_page import AppBasePage


class LivePage(AppBasePage, BaseCase):
    name = '直播页面'

    # 今日首发游戏名称
    game_name = (MobileBy.ID, 'com.smwl.x7market:id/banner_game_name_tv')

    # 直播中icon
    live_icon = (MobileBy.ID, 'com.smwl.x7market:id/living_entrance_ll')

    # 预告时间icon
    live_time_icon = (MobileBy.ID, 'com.smwl.x7market:id/live_time_entrance_ll')

    # 首页搜索游戏框
    search_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

    # 首页搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 直播输入框
    live_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_bottom_tv')

    # 键盘输入框
    keyboard_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_et')

    # 发送
    send_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_send_tv')

    # 收起底部
    retract_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_live_clean_cl')

    # 直播礼物
    live_gift_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_bottom_gift_iv')

    # 赠送/连击
    give_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/choosed_action_gift_text')

    # 支付密码
    password_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/smallhao_alertdialog_tv_message')

    # 确认支付
    ensure_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/alertdialog_btn_ensure')

    # 底部群聊icon
    group_icon_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_bottom_group_iv')

    # 加入粉丝群
    join_group_loc = (MobileBy.ID, 'com.smwl.x7market:id/fan_group_join_tv')

    # 群聊直播
    group_live_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_bg_iv')

    # 群聊直播预告
    group_live_time = (MobileBy.ID, 'com.smwl.x7market:id/live_entrance_tv')

    # 群聊更多
    more_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/toolbar_right_iv')

    # 退出群聊
    exit_group_loc = (MobileBy.ID, 'com.smwl.x7market:id/team_member_teamState_btn')

    # 确定
    confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_basics_ensure_tv')
    confirm_btn_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/confirm_action')

    # 群聊输入框
    group_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_editTextMessage_et')

    # 玩法规则
    live_rule_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_rule_entrance_desc_tv')

    # 规则弹窗
    rule_title_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("玩法规则")')

    # 观众人数
    audience_num_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_game_live_audiences_num_tv')

    # 活跃排行
    active_rank_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("活跃排行")')

    # 直播设置
    live_settings_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_game_live_setting_iv')

    # 礼物特效
    gift_effect_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("礼物特效")')

    # 暂不开启
    cancel_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_open_overlay_permission_cancel_btn')

    # 直播反馈
    live_feedback_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("直播反馈")')

    # 反馈输入框
    feedback_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_feedback_et')

    # 提交
    commit_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_feedback_commit_tv')

    # 直播分享
    share_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("分享")')

    # 微信分享
    wechat_share = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("微信")')

    # QQ分享
    qq_share = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("QQ")')

    # 直播分享渠道
    share_channel = [wechat_share, qq_share]

    def search_live(self):
        """
        搜索直播
        :return:
        """
        try:
            live_game = self.wait_element_is_visible(self.game_name, '获取首发游戏名称').get_text()
            self.wait_element_is_visible(self.search_game_loc, '首页搜索游戏框').click()
            self.wait_element_is_visible(self.search_game_loc, '输入游戏名称').send_keys(live_game)
            self.delay(1)
            self.wait_element_is_visible(self.search_btn_loc, '搜索').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/living_entrance_ll'):
                self.logger.info('首发游戏正在直播')
                self.wait_element_is_visible(self.live_icon, '直播中icon').click()
                text = self.wait_element_is_visible(self.live_input_loc, '获取控件文本').get_text()
                return text
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_time_entrance_tip_tv'):
                self.logger.info('主播离开一下')
                self.wait_element_is_visible(self.live_time_icon, '预告时间icon').click()
                text = self.wait_element_is_visible(self.live_input_loc, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('首发游戏没有直播')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def live_speak(self, msg):
        """
        直播发言
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_bottom_tv'):
                self.wait_element_is_visible(self.live_input_loc, '直播输入框').click()
                self.wait_element_is_visible(self.keyboard_input_loc, '键盘输入框').send_keys(msg)
                self.wait_element_is_visible(self.send_btn_loc, '发送').click()
                self.wait_element_is_visible(self.retract_btn_loc, '收起底部键盘').click()
            else:
                self.get_page_screenshot()
                self.logger.error("定位直播输入框异常")
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def alert_message(self):
        """
        判断是否发言违规
        :return:
        """
        max_attempts = 5    # 最大尝试次数
        attempts = 0
        while attempts < max_attempts:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/message_item_alert'):
                return True
            else:
                self.swipe_by_coordinates(360, 1400, 360, 1900, 1000)
                attempts += 1
        raise Exception(f"尝试了{max_attempts}次后仍未找到违规消息")

    def live_gift(self, password):
        """
        直播送礼
        :param password:
        :return:
        toast: XXX赠送成功
        """
        self.wait_element_is_visible(self.live_gift_loc, '直播送礼').click()
        self.wait_element_is_visible(self.give_btn_loc, '赠送').click()
        self.wait_element_is_visible(self.confirm_btn_loc2, '确定').click()
        self.delay(1)
        self.wait_element_is_visible(self.password_btn_loc, '输入支付密码').send_keys(password)
        self.wait_element_is_visible(self.ensure_btn_loc, '确认支付').click()
        self.delay(1)
        try:
            text = self.wait_element_is_visible(self.give_btn_loc, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error("定位toast异常")
            raise e

    def join_group(self):
        """
        加入群聊
        :return:
        """
        try:
            self.wait_element_is_visible(self.group_icon_loc, '底部群聊icon').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/fan_group_join_tv'):
                self.wait_element_is_visible(self.join_group_loc, '加入粉丝群').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_open_overlay_permission_title_tv'):
                    self.wait_element_is_visible(self.cancel_btn_loc, '暂不开启').click()
                    self.delay(1)
                text = self.wait_element_is_visible(self.group_input_loc, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error("定位加入粉丝群异常")
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error("定位群聊卡片异常")
            raise e

    def enter_live(self):
        """
        群聊进入直播
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_bg_iv'):
                self.wait_element_is_visible(self.group_live_loc,'群聊直播').click()
                self.delay(1)
                text = self.wait_element_is_visible(self.live_input_loc,'获取控件文本').get_text()
                return text
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_entrance_tv'):
                self.wait_element_is_visible(self.group_live_time, '群聊直播预告').click()
                self.delay(1)
                text = self.wait_element_is_visible(self.live_input_loc, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error("定位群聊直播异常")
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def exit_group(self):
        """
        退出群聊
        :return:
        """
        try:
            self.wait_element_is_visible(self.group_icon_loc, '底部群聊icon').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_open_overlay_permission_title_tv'):
                self.wait_element_is_visible(self.cancel_btn_loc, '暂不开启').click()
                self.delay(1)
            self.wait_element_is_visible(self.more_btn_loc, '更多').click()
            self.click_remind_text()
            self.swipe_to_capture_element('退出群聊')
            self.wait_element_is_visible(self.exit_group_loc, '退出群聊').click()
            self.wait_element_is_visible(self.confirm_btn_loc, '确认').click()
            self.delay(2)
            text = self.wait_element_is_visible(self.live_input_loc, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def close_gift_effect(self):
        """
        关闭礼物特效
        :return:
        toast:已关闭礼物特效
        """
        max_attempts = 3  # 最大尝试次数
        attempts = 0
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
        while attempts < max_attempts:
            try:
                self.wait_element_is_visible(self.gift_effect_loc, '关闭礼物特效').click()
                if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                    break
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error('关闭礼物特效失败')
                attempts += 1
                if attempts >= max_attempts:
                    raise e

    def live_rule(self):
        """
        直播规则
        :return:
        """
        try:
            self.wait_element_is_visible(self.live_rule_loc, '玩法规则').click()
            text = self.wait_element_is_visible(self.rule_title_loc, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise

    def live_audience(self):
        """
        直播观众列表
        :return:
        """
        try:
            self.wait_element_is_visible(self.audience_num_loc, '观众列表').click()
            text = self.wait_element_is_visible(self.active_rank_loc, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def enter_live_feedback(self):
        """
        进入直播反馈页面
        :return:
        """
        self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
        self.wait_element_is_visible(self.live_feedback_loc, '直播反馈').click()

    def live_feedback(self, content):
        """
        直播反馈
        :param content:
        :return:
        toast:请输入六个字以上的问题描述。
        toast:感谢您的反馈
        """
        self.wait_element_is_visible(self.feedback_input_loc, '输入内容').send_keys(content)
        self.wait_element_is_visible(self.commit_btn_loc, '提交').click()
        self.delay(0.5)
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error("定位toast异常")
            raise e

    def live_share(self):
        """
        直播分享
        :return:
        """
        max_attempts = 3  # 最大尝试次数
        attempts = 0
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/x7_game_live_setting_iv', 5):
            self.wait_element_is_visible(self.live_settings_loc, '直播设置').click()
            while attempts < max_attempts:
                try:
                    self.wait_element_is_visible(self.share_btn_loc, '直播分享').click()
                    if self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_share_link_tv'):
                        break
                    else:
                        continue
                except Exception as e:
                    self.get_page_screenshot()
                    self.logger.error('直播分享失败')
                    attempts += 1
                    if attempts >= max_attempts:
                        raise e
            try:
                s = random.choice(self.share_channel)
                self.wait_element_is_visible(s, '分享').click()
                self.delay(2)
                self.system_allow_permission()
                text = self.get_current_package()
                return text
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error("定位分享渠道异常")
                raise e
        else:
            self.get_page_screenshot()
            self.logger.error("定位直播设置异常")
            raise Exception("定位直播设置异常")

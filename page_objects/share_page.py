# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: share_page.py
# @Author: Test-hejunrong
# @Time: 2024/6/17 11:56

import random
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class SharePage(AppBasePage, BaseCase):
    name = '分享页面'

    # 微信好友分享
    wechat_friend_share = (MobileBy.XPATH, '//android.view.View[@text="微信好友"]')
    wechat_friend_share2 = (MobileBy.XPATH, '//android.widget.TextView[@text="微信好友"]')

    # QQ好友分享
    qq_friend_share = (MobileBy.XPATH, '//android.view.View[@text="QQ好友"]')
    qq_friend_share2 = (MobileBy.XPATH, '//android.widget.TextView[@text="QQ好友"]')

    # 微信朋友圈分享
    wechat_circle_share = (MobileBy.XPATH, '//android.view.View[@text="朋友圈"]')
    wechat_circle_share2 = (MobileBy.XPATH, '//android.widget.TextView[@text="朋友圈"]')

    # 随机选择分享渠道
    share_channel = [wechat_friend_share, qq_friend_share, wechat_circle_share]
    share_channel2 = [wechat_friend_share2, qq_friend_share2, wechat_circle_share2]

    # 小7群聊分享
    group_chat_share = (MobileBy.XPATH, '//android.widget.TextView[@text="小7群聊"]')

    def invite_share(self):
        """
        邀请有奖分享（微信/QQ）
        :return:
        """
        s = random.choice(self.share_channel)
        self.wait_element_is_visible(s, '随机选择分享渠道').double_click()
        self.delay(1)
        self.system_allow_permission()
        text = self.get_current_package()
        return text

    def other_share(self):
        """
        游戏、帖子、小号分享（微信/QQ）
        :return:
        """
        s = random.choice(self.share_channel2)
        self.wait_element_is_visible(s, '随机选择分享渠道').click()
        self.delay(1)
        self.system_allow_permission()
        text = self.get_current_package()
        return text

    def group_share(self):
        """
        小7群聊分享
        :return:
        """
        self.wait_element_is_visible(self.group_chat_share, '小7群聊分享').click()
        self.swipe_to_capture_element('AUTO')
        self.wait_element_is_visible('//android.widget.TextView[@text="AUTO"]').click()
        text = self.get_current_package()
        return text

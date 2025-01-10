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

    def channel_share(self):
        """
        邀请有奖、游戏、帖子、小号分享（微信/QQ）
        :return:
        """
        s1 = random.choice(self.share_channel)
        s2 = random.choice(self.share_channel2)
        try:
            if self.wait(MobileBy.XPATH, '//android.view.View[@text="微信好友"]'):
                self.wait_element_is_visible(s1, '随机选择分享渠道').click()
            elif self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="微信好友"]'):
                self.wait_element_is_visible(s2, '随机选择分享渠道').click()
            else:
                self.get_page_screenshot()
                self.logger.error('分享渠道未找到')
        except Exception as e:
            self.get_page_screenshot()
            raise e
        self.delay(2)
        self.system_allow_permission()
        text = self.get_current_package()
        return text

    def group_share(self, name):
        """
        小7群聊分享
        :param name:群聊名称
        :return:
        """
        self.wait_element_is_visible(self.group_chat_share, '小7群聊分享').click()
        self.swipe_to_capture_element(name)
        self.wait_element_is_visible(f'//android.widget.TextView[@text="{name}"]').click()
        text = self.get_current_package()
        return text

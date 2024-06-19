# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: share_page.py
# @Author: Test-hejunrong
# @Time: 2024/6/17 11:56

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

    # 小7群聊分享
    group_chat_share = (MobileBy.XPATH, '//android.widget.TextView[@text="小7群聊"]')

    def share_wechat(self):
        """
        微信好友分享（邀请有奖）
        :return:
        """
        self.wait_element_is_visible(self.wechat_friend_share, '微信好友分享').click()
        self.miui_allow_permission()
        text = self.get_current_package()
        return text

    def share_wechat2(self):
        """
        微信好友分享（游戏、帖子、小号、直播）
        :return:
        """
        self.wait_element_is_visible(self.wechat_friend_share2, '微信好友分享').click()
        self.miui_allow_permission()
        text = self.get_current_package()
        return text

    def share_circle(self):
        """
        微信朋友圈分享（邀请有奖）
        :return:
        """
        self.wait_element_is_visible(self.wechat_circle_share, '微信朋友圈分享').click()
        self.miui_allow_permission()
        text = self.get_current_package()
        return text

    def share_circle2(self):
        """
        微信朋友圈分享（游戏、帖子、小号、直播）
        :return:
        """
        self.wait_element_is_visible(self.wechat_circle_share2, '微信朋友圈分享').click()
        self.miui_allow_permission()
        text = self.get_current_package()
        return text

    def share_qq(self):
        """
        QQ好友分享（邀请有奖）
        :return:
        """
        self.wait_element_is_visible(self.qq_friend_share, 'QQ好友分享').click()
        self.miui_allow_permission()
        text = self.get_current_package()
        return text

    def share_qq2(self):
        """
        QQ好友分享（游戏、帖子、小号、直播）
        :return:
        """
        self.wait_element_is_visible(self.qq_friend_share2, 'QQ好友分享').click()
        self.miui_allow_permission()
        text = self.get_current_package()
        return text

    def share_group(self):
        """
        小7群聊分享
        :return:
        """
        self.wait_element_is_visible(self.group_chat_share, '小7群聊分享').click()
        self.scroll_to_capture_element('AUTO')
        self.wait_element_is_visible('//android.widget.TextView[@text="AUTO"]').click()
        text = self.get_current_package()
        return text

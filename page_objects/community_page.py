# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: community_page.py
# @Author:hejunrong
# @Time : 2023/11/2 14:47

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class CommunityPage(AppBasePage, BaseCase):
    name = '玩家圈子'

    # 新建icon
    create_icon_loc = (MobileBy.XPATH,'//android.widget.FrameLayout[@resource-id="com.smwl.x7market:id/community_publish_sl"]/android.widget.ImageView')

    # 点赞图标
    like_icon_loc = (MobileBy.XPATH,'(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/click_like_iv"])[1]')

    #头像icon
    head_sculpture_icon_loc = (MobileBy.ID,'(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/comment_user_avatar_iv"])[1]')

    # 内容编辑
    edit_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/ed_user_comment')

    # 发布按钮
    release_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/video_publish_tv')

    # 社区页评论输入框
    comment_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/myview_userReply_gameImpress_tv')

    # 输入框
    comment_input_loc = (MobileBy.ID,'com.smwl.x7market:id/yunXin_messageEdit_editTextMessage_et')

    # 评论发送icon
    send_icon_loc = (MobileBy.ID,'com.smwl.x7market:id/yunXin_messageEdit_commit_iv')


    def community_create(self):
        """
        新建帖子
        :return:
        """
        self.wait_element_is_visible(self.create_icon_loc, '新建').click()
        self.wait_element_is_visible(self.edit_btn_loc, '输入文本').send_keys('这个游戏好玩吗?')
        self.wait_element_is_visible(self.release_btn_loc, '发布').click()


    def community_like(self):
        """
        社区页点赞
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH,'//*[@text="只看楼主"]'):
                self.wait_element_is_visible(self.like_icon_loc, '点赞').click()
            else:
                self.get_page_screenshot()
                self.logger.error('帖子内页异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def community_comment(self):
        """
        社区页评论
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH,'//*[@text="只看楼主"]'):
                self.wait_element_is_visible(self.comment_btn_loc,'点击评论输入框').click()
                self.wait_element_is_visible(self.comment_input_loc,'输入评论内容').send_keys('这个游戏好玩吗?')
                self.wait_element_is_visible(self.send_icon_loc, '发送').click()
                self.logger.info('帖子内页正常')
            else:
                self.get_page_screenshot()
                self.logger.error('帖子内页异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e

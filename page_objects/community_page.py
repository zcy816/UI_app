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

    # 点赞数
    like_num_loc =(MobileBy.XPATH,'(//android.widget.TextView[@resource-id="com.smwl.x7market:id/comment_like_amount_tv"])[1]')

    #评论图标
    comment_icon_loc = (MobileBy.XPATH,'(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/comment_replies_icon_iv"])[1]')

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

    # 最新帖子
    new_post_loc = (MobileBy.XPATH,'(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/more_operate_iv"])[1]')

    # 编辑
    edit_btn_loc2 = (MobileBy.XPATH,'//android.widget.TextView[@text="编辑"]')

    # 删除
    delete_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/x7_edit_send_comment_delete_iv')

    # 确定
    confirm_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/dialog_user_realname_ensure_btn')


    def create_post(self):
        """
        新建帖子
        :return:
        """
        try:
            self.wait_element_is_visible(self.create_icon_loc, '新建').click()
            self.wait_element_is_visible(self.edit_btn_loc, '输入文本').send_keys('这个游戏好玩吗?')
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def release_post(self):
        """
        发布帖子
        :return:
        toast:发布成功
        """
        try:
            self.wait_element_is_visible(self.release_btn_loc, '发布').click()
            return self.get_toast_msg()
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def edit_post(self):
        """
        编辑帖子
        :return:
        """
        try:
            self.wait_element_is_visible(self.new_post_loc,'最新发布').click()
            self.wait_element_is_visible(self.edit_btn_loc2,'编辑').click()
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def delete_post(self):
        """
        删除帖子
        :return:
        toast:删除成功
        """
        try:
            self.wait_element_is_visible(self.delete_btn_loc, '删除').click()
            self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
            return self.get_toast_msg()
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def like_post(self):
        """
        点赞帖子
        :return:
        """
        try:
            text1 = self.wait_element_is_visible(self.like_num_loc, '点赞数1').get_text()
            self.delay(2)
            self.wait_element_is_visible(self.like_icon_loc, '点赞').click()
            self.delay(3)
            text2 = self.wait_element_is_visible(self.like_num_loc, '点赞数2').get_text()
            return text1,text2
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def comment_post(self):
        """
        评论帖子
        :return:
        toast:发布成功
        """
        try:
            self.wait_element_is_visible(self.comment_icon_loc, '评论图标').click()
            self.wait_element_is_visible(self.comment_btn_loc,'点击评论输入框').click()
            self.wait_element_is_visible(self.comment_input_loc,'输入评论内容').send_keys('这个游戏好玩吗?')
            self.wait_element_is_visible(self.send_icon_loc, '发送').click()
            return self.get_toast_msg()
        except Exception as e:
            self.get_page_screenshot()
            raise e


if __name__ == '__main__':
    from appium import webdriver
    from appium.webdriver.common.mobileby import MobileBy
    from common.base_case import BaseCase
    from page_objects.Game_page import GamePage


    desird_caps = {
        "platformName": "Android",
        "deviceName": "emulator-5554",
        "appPackage": "com.smwl.x7market",
        # "automationName": 'UIAutomator2',
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        "unicodeKeyboard": True,
        # 不清理缓存数据
        'noReset': True
        # 测试前后会卸载相关APP，必现搭配APP参数使用，否则会报错
        # 'fullReset': True,
        # 'app': 'D:../xx.apk'
    }

    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    page = GamePage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('游戏')
    page.enter_search_page('爱琳诗篇-新征程')
    page.enter_details_page()
    page.enter_community_page()
    cp = CommunityPage(driver)
    cp.like_post()
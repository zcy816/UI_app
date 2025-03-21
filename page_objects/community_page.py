# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: community_page.py
# @Author: Test-hejunrong
# @Time: 2023/11/2 14:47

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.share_page import SharePage


class CommunityPage(AppBasePage, BaseCase):
    name = '社区功能'

    # 搜索输入框
    search_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/community_search_rl')

    # 搜索输入框2
    search_input_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/community_search_et')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/community_search_tv')

    # 搜索最新
    search_new_loc = (MobileBy.ID, 'com.smwl.x7market:id/search_result_newest_tv')

    # 搜索返回
    search_back_loc = (MobileBy.ID, 'com.smwl.x7market:id/community_search_back_iv')

    # 新建帖子按钮
    create_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/community_publish_sl')

    # 发布内容
    first_content_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/comment_summary_tv").instance(0)')

    # 评论输入框
    comment_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/myview_userReply_gameImpress_tv')

    # 内容编辑
    edit_content_loc = (MobileBy.ID, 'com.smwl.x7market:id/ed_user_comment')

    # 发布按钮
    release_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/video_publish_tv')

    # 发布顺序
    order_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/view_comment_select_order_iv')

    # 最新发布
    new_release_loc = (MobileBy.ID, 'com.smwl.x7market:id/community_newest_comment_order')

    # 云信输入框
    comment_input_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_editTextMessage_et')

    # 云信发送按钮
    send_icon_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_commit_iv')

    # 点赞icon
    like_icon_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/click_like_iv").instance(1)')

    # 点赞数
    like_num_loc = (MobileBy.ID, 'com.smwl.x7market:id/click_like_number_tv')

    # 更多按钮
    more_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_more_operate_tv')

    # 分享按钮
    share_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("分享")')

    # 取消按钮
    cancel_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("取消")')

    # 编辑
    edit_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("编辑")')

    # 删除
    delete_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_edit_send_comment_delete_iv')

    # 确定
    confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    def release_post(self, content):
        """
        发布帖子
        :param content:
        :return:
        """
        self.wait_element_is_visible(self.create_btn_loc, '新建').click()
        self.wait_element_is_visible(self.edit_content_loc, '输入文本').send_keys(content)
        self.wait_element_is_visible(self.release_btn_loc, '发布').click()
        self.delay(5)
        try:
            text = self.wait_element_is_visible(self.first_content_loc, '发布内容').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def search_post(self, content):
        """
        搜索进入帖子内页
        :param content:
        :return:
        """
        try:
            if self.wait(MobileBy.ID, "com.smwl.x7market:id/community_search_rl", 10):
                self.wait_element_is_visible(self.search_input_loc, '搜索输入框').click()
                self.wait_element_is_visible(self.search_input_loc2, '输入文本').send_keys(content)
                self.wait_element_is_visible(self.search_btn_loc, '搜索').click()
                if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("全部")', 10):
                    self.wait_element_is_visible(self.search_new_loc, '最新').click()
                    if self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{content}").instance(1)', 10):
                        search_result = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{content}").instance(1)')
                        self.wait_element_is_visible(search_result, '进入内页').click()
                    else:
                        self.get_page_screenshot()
                        self.logger.error('搜索结果异常,无法进入内页')
                else:
                    self.get_page_screenshot()
                    self.logger.error('搜索功能异常')
            else:
                self.get_page_screenshot()
                self.logger.error('定位搜索框异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def comment_post(self, content):
        """
        评论帖子
        :param content:
        :return:
        toast:发布成功
        """
        self.wait_element_is_visible(self.comment_input_loc, '点击评论输入框').click()
        self.wait_element_is_visible(self.comment_input_loc2, '输入内容').send_keys(content)
        self.delay(0.5)
        self.wait_element_is_visible(self.send_icon_loc, '发送').click()
        self.delay(0.5)
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('toast定位失败')
            raise e

    def like_post(self):
        """
        点赞帖子
        :return:
        """
        try:
            self.wait_element_is_visible(self.like_icon_loc, '点赞icon').click()
            self.delay(1)
            number = self.wait_element_is_visible(self.like_num_loc, '点赞数')
            text = number.get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('点赞失败')
            raise e

    def share_post(self):
        """
        分享帖子
        :return:
        """
        max_attempts = 3  # 最大尝试次数
        attempts = 0
        self.wait_element_is_visible(self.more_btn_loc, '更多').click()
        while attempts < max_attempts:
            try:
                self.wait_element_is_visible(self.share_btn_loc, '分享').click()
                self.delay(2)
                if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("朋友圈")'):
                    break
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error('分享帖子失败')
                attempts += 1
                if attempts >= max_attempts:
                    raise e
        sp = SharePage(self.driver)
        try:
            text = sp.channel_share()
            self.delay(5)
            # 返回APP
            self.return_app()
            # 清除第三方分享进程
            self.clear_share_process()
            self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def delete_post(self):
        """
        删除帖子
        :return:
        toast:删除成功
        """
        self.wait_element_is_visible(self.more_btn_loc, '更多').click()
        self.wait_element_is_visible(self.edit_btn_loc, '编辑').click()
        self.delay(2)
        self.wait_element_is_visible(self.delete_btn_loc, '删除').click()
        self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
        self.delay(0.5)
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('toast定位失败')
            raise e

# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_community.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:11

import pytest
import allure
from common.base_case import BaseCase
from page_objects.community_page import CommunityPage


@pytest.mark.post
@allure.feature('社区功能')
class TestCommunity(BaseCase):
    name = "社区功能"
    content = "这个游戏好玩吗"
    comment = "大佬带带我"

    @pytest.mark.run(order=42)
    @allure.title('发布帖子')
    def test_create_post(self, to_community_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、发布帖子
        text = cp.release_post(self.content)
        # 3、断言
        try:
            assert text == self.content
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=43)
    @allure.title('评论帖子')
    def test_comment_post(self, to_community_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、进入帖子内页
        cp.enter_post(self.content)
        # 3、评论帖子
        toast = cp.comment_post(self.comment)
        # 4、断言
        try:
            assert toast == "发布成功" or "提交成功" in toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=44)
    @allure.title('点赞帖子')
    def test_like_post(self, to_community_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、点赞评论
        text = cp.like_post()
        # 3、断言
        try:
            assert text == '1'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=45)
    @pytest.mark.skip(reason="需要审核通过才能分享,人工测试")
    @allure.title('分享帖子')
    def test_share_post(self, to_community_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、微信好友分享
        text = cp.share_post()
        # 3、断言
        try:
            assert text == 'com.tencent.mm' or text == 'com.tencent.mobileqq'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=46)
    @allure.title('删除帖子')
    def test_delete_post(self, to_community_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、删除
        toast = cp.delete_post()
        # 3、断言
        try:
            assert toast == "删除成功"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

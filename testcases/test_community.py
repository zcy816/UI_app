# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_community.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:11

import pytest
from common.base_case import BaseCase
from page_objects.community_page import CommunityPage


class TestCommunity(BaseCase):
    name = "玩家圈子"

    @pytest.mark.run(order=18)
    @pytest.mark.post
    # @pytest.mark.skip(reason='bug未修复')
    def test_create_post(self, to_community_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、发布帖子
        text = cp.release_post("这个游戏好玩吗")
        # 3、断言
        try:
            assert text == "这个游戏好玩吗"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=19)
    @pytest.mark.post
    @pytest.mark.skip(reason='bug未修复')
    def test_comment_post(self, to_community_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、搜索帖子
        cp.search_post("这个游戏好玩吗")
        # 3、评论帖子
        toast = cp.comment_post("大佬带带我")
        # 4、断言
        try:
            assert toast == "发布成功"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=20)
    @pytest.mark.post
    @pytest.mark.skip(reason='bug未修复')
    def test_like_post(self, to_community_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、点赞评论
        text1, text2 = cp.like_post()
        # 3、断言
        try:
            assert text1 < text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=21)
    @pytest.mark.post
    @pytest.mark.skip(reason='bug未修复')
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

    @pytest.mark.run(order=22)
    @pytest.mark.post
    @pytest.mark.skip(reason='bug未修复')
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

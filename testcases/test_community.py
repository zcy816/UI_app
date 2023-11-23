# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_community.py
# @Author:hejunrong
# @Time : 2023/11/6 20:11

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.community_page import CommunityPage

class TestCommunity(BaseCase):
    name = "玩家圈子"

    @pytest.mark.community
    def test_create(self,to_community_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、新建帖子
        cp.create_post()
        # 3、发布帖子
        cp.release_post()
        # 4、断言
        try:
            assert cp.get_toast_msg() == '发送成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.community
    def test_delete(self, to_community_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、编辑发布的帖子
        cp.edit_post()
        # 3、删除
        cp.delete_post()
        # 4、断言
        try:
            assert cp.get_toast_msg() == '删除成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.community
    def test_like(self,to_community_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、点赞
        text1,text2 = cp.like_post()
        # 3、断言
        try:
            assert text1 < text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.community
    def test_comment(self,to_community_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入社区页
        cp = CommunityPage(to_community_page)
        # 2、评论帖子
        cp.comment_post()
        cp.delay(3)
        # 3、断言
        try:
            assert cp.get_toast_msg() == '发布成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')
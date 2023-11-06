# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_authentication.py
# @Author:hejunrong
# @Time : 2023/10/30 15:58

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.authentication import Authentication
from page_objects.community_page import CommunityPage
from page_objects.monthcard_page import MonthCardPage
from page_objects.live_page import LivePage
from page_objects.IM_page import Impage


class TestAuthentication(BaseCase):
    name = "实名认证"


    def test_settings_authentication(self, to_authentication_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入设置页面
        A = Authentication(to_authentication_page)
        # 3、实名认证
        text = A.to_authentication()
        # 4、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_award_authentication(self, to_trial_award_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入试玩有奖页面
        A = Authentication(to_trial_award_page)
        # 2、实名认证
        A.authentication_popur()
        text = A.to_authentication()
        # 3、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_monthcard_authentication(self, to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡页面
        mp = MonthCardPage(to_monthcard_page)
        # 2、点击支付
        mp.payment()
        # 3、确认支付
        mp.result()
        # 4、实名认证
        A = Authentication(to_monthcard_page)
        A.authentication_popur()
        text = A.to_authentication()
        # 5、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_signin_authentication(self, to_signin_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入签到页面
        A = Authentication(to_signin_page)
        # 2、实名认证
        A.authentication_popur()
        text = A.to_authentication()
        # 3、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_cloud_authentication(self, to_cloudgame_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入云玩页面
        A = Authentication(to_cloudgame_page)
        # 2、实名认证
        A.authentication_popur()
        text = A.to_authentication()
        # 3、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_community_create_authentication(self, to_post_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入玩家圈子
        cp = CommunityPage(to_post_page)
        # 2、新建帖子
        cp.community_create()
        # 3、实名认证
        A = Authentication(to_post_page)
        A.authentication_popur()
        text = A.to_authentication()
        # 4、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_community_comment_authentication(self, to_post_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入玩家圈子
        cp = CommunityPage(to_post_page)
        # 2、评论内容
        cp.community_comment()
        # 3、实名认证
        A = Authentication(to_post_page)
        A.authentication_popur()
        text = A.to_authentication()
        # 4、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_live_speak_authentication(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播
        lp = LivePage(to_live_page)
        # 2、直播发言
        lp.live_speak()
        # 3、实名认证
        A = Authentication(to_live_page)
        A.authentication_popur()
        text = A.to_authentication()

        # 3、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_live_gift_authentication(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播
        lp = LivePage(to_live_page)
        # 2、直播送礼
        lp.live_gift()
        # 3、实名认证
        A = Authentication(to_live_page)
        A.authentication_popur()
        text = A.to_authentication()
        # 5、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_live_group_authentication(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播
        lp = LivePage(to_live_page)
        # 2、直播群聊
        lp.live_group()
        # 3、实名认证
        A = Authentication(to_live_page)
        A.authentication_popur()
        text = A.to_authentication()
        # 4、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_im_create_authentication(self, to_im_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表
        I = Impage(to_im_page)
        # 2、创建群聊
        I.create()
        # 3、实名认证
        A = Authentication(to_im_page)
        A.authentication_popur()
        text = A.to_authentication()
        # 5、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_im_send_authentication(self, to_im_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表
        I = Impage(to_im_page)
        # 2、进入群聊
        I.select_Im_by_name()
        # 3、发送消息
        I.send_messages()
        # 4、实名认证
        A = Authentication(to_im_page)
        A.authentication_popur()
        text = A.to_authentication()
        # 5、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

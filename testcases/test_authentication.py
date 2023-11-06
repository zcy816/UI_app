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
from page_objects.settings_page import SettingsPage
from page_objects.My_page import MyPage
from page_objects.award_page import AwardPage
from page_objects.details_page import DetailsPage
from page_objects.monthcard_page import MonthCardPage
from page_objects.sign_in_page import SignInPage
from page_objects.live_page import LivePage
from page_objects.IM_page import Impage

class TestAuthentication(BaseCase):
    name = "实名认证"

    def test_settings_authentication(self,to_settings_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入设置页面
        sp = SettingsPage(to_settings_page)
        # 2、选择安全与绑定
        sp.security()
        # 3、实名认证
        text = sp.authentication()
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


    def test_award_authentication(self, to_award_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入有奖任务页面
        ap = AwardPage(to_award_page)
        # 2、点击试玩有奖
        ap.trial()
        # 3、报名任务
        ap.register()
        # 4、实名认证
        text = ap.authentication()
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


    def test_monthcard_authentication(self, to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入有奖任务页面
        mp = MonthCardPage(to_monthcard_page)
        # 2、点击试玩有奖
        mp.payment()
        # 3、报名任务
        mp.result()
        # 4、实名认证
        text = mp.authentication()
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
        sp = SignInPage(to_signin_page)
        # 2、点击签到按钮
        sp.sign_in()
        # 3、实名认证
        text = sp.authentication()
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


    def test_cloud_authentication(self, to_search_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入首页搜索
        dp = DetailsPage(to_search_page)
        # 2、进入游戏详情页
        dp.home_search()
        # 3、点击云玩
        dp.cloud_game()
        # 4、实名认证
        text = dp.authentication()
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


    def test_community_authentication(self, to_search_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入首页搜索
        dp = DetailsPage(to_search_page)
        dp.home_search()
        # 2、进入游戏详情页
        dp.enter_details()
        # 3、点击社区页评论
        dp.community()
        # 4、实名认证
        text = dp.authentication()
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


    def test_live_speak_authentication(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入首页搜索
        lp = LivePage(to_live_page)
        # 2、进入直播
        lp.enter_live()
        # 3、直播发言
        lp.live_speak()
        # 4、实名认证
        text = lp.authentication()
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

    def test_live_gift_authentication(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入首页搜索
        lp = LivePage(to_live_page)
        # 2、进入直播
        lp.enter_live()
        # 3、直播送礼
        lp.live_gift()
        # 4、实名认证
        text = lp.authentication()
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
        # 1、进入首页搜索
        lp = LivePage(to_live_page)
        # 2、进入直播
        lp.enter_live()
        # 3、直播群聊
        lp.live_group()
        # 4、实名认证
        text = lp.authentication()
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


    def test_im_create_authentication(self, to_im_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊页面
        ip = Impage(to_im_page)
        # 2、创建群聊
        ip.create()
        # 3、实名认证
        text = ip.authentication()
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
        # 1、进入群聊页面
        ip = Impage(to_im_page)
        # 2、选择群聊
        ip.select_Im_by_name()
        # 3、发送消息
        ip.send_messages()
        # 4、实名认证
        text = ip.authentication()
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
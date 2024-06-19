# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_share.py
# @Author: Test-hejunrong
# @Time: 2024/6/17 16:40

import pytest
from common.base_case import BaseCase
from page_objects.share_page import SharePage


class TestShare(BaseCase):
    name = "分享功能"

    @pytest.mark.run(order=81)
    @pytest.mark.share
    def test_invite_share_wechat(self, to_invite_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入邀请有奖页面
        sp = SharePage(to_invite_page)
        # 2、分享到微信好友
        text = sp.share_wechat()
        # 3、断言
        try:
            assert text == 'com.tencent.mm'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            sp.clear_share_process()
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=82)
    @pytest.mark.share
    def test_invite_share_circle(self, to_invite_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入邀请有奖页面
        sp = SharePage(to_invite_page)
        # 2、分享到微信朋友圈
        text = sp.share_circle()
        # 3、断言
        try:
            assert text == 'com.tencent.mm'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            sp.clear_share_process()
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=83)
    @pytest.mark.share
    def test_invite_share_qq(self, to_invite_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入邀请有奖页面
        sp = SharePage(to_invite_page)
        # 2、分享到QQ好友
        text = sp.share_qq()
        # 3、断言
        try:
            assert text == 'com.tencent.mobileqq'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=84)
    @pytest.mark.share
    def test_role_share_wechat(self, to_role_share_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入小号页面
        sp = SharePage(to_role_share_page)
        # 2、分享到微信好友
        text = sp.share_wechat2()
        # 3、断言
        try:
            assert text == 'com.tencent.mm'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            sp.restart_app()
            sp.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=85)
    @pytest.mark.share
    def test_role_share_circle(self, to_role_share_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入小号页面
        sp = SharePage(to_role_share_page)
        # 2、分享到微信朋友圈
        text = sp.share_circle2()
        # 3、断言
        try:
            assert text == 'com.tencent.mm'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            sp.restart_app()
            sp.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=86)
    @pytest.mark.share
    def test_role_share_qq(self, to_role_share_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入小号页面
        sp = SharePage(to_role_share_page)
        # 2、分享到QQ好友
        text = sp.share_qq2()
        # 3、断言
        try:
            assert text == 'com.tencent.mobileqq'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=87)
    @pytest.mark.share
    def test_game_share_wechat(self, to_game_share_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入游戏详情页
        sp = SharePage(to_game_share_page)
        # 2、分享到微信好友
        text = sp.share_wechat2()
        # 3、断言
        try:
            assert text == 'com.tencent.mm'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            sp.restart_app()
            sp.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=88)
    @pytest.mark.share
    def test_game_share_circle(self, to_game_share_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入游戏详情页
        sp = SharePage(to_game_share_page)
        # 2、分享到微信朋友圈
        text = sp.share_circle2()
        # 3、断言
        try:
            assert text == 'com.tencent.mm'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            sp.restart_app()
            sp.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=89)
    @pytest.mark.share
    def test_game_share_qq(self, to_game_share_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入游戏详情页
        sp = SharePage(to_game_share_page)
        # 2、分享到QQ好友
        text = sp.share_qq2()
        # 3、断言
        try:
            assert text == 'com.tencent.mobileqq'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_game_info.py
# @Author: Test-hejunrong
# @Time: 2025/10/21 16:30

import pytest
import allure
from common.base_case import BaseCase
from page_objects.Game_page import GamePage

@pytest.mark.run(order=7)
@pytest.mark.info
@allure.feature('游戏信息')
class TestGameInfo(BaseCase):
    name = "游戏信息"

    @allure.title('游戏开服')
    def test_game_kaifu(self, to_game_info_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        gp = GamePage(to_game_info_page, udid)
        # 2、查看游戏开服
        text = gp.view_game_kaifu()
        # 3、断言
        try:
            assert text == '开服正常'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('游戏公告')
    def test_game_notice(self, to_game_info_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        gp = GamePage(to_game_info_page, udid)
        # 2、查看游戏公告
        text = gp.view_notice()
        # 3、断言
        try:
            assert text == '公告正常'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('游戏介绍')
    def test_game_introduction(self, to_game_info_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        gp = GamePage(to_game_info_page, udid)
        # 2、查看游戏介绍:天天送xxx
        text = gp.view_introduction()
        # 3、断言
        try:
            assert text == '天天送xxx正常'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('游戏代金券')
    def test_game_voucher(self, to_game_info_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        gp = GamePage(to_game_info_page, udid)
        # 2、查看游戏代金券
        text = gp.view_voucher()
        # 3、断言
        try:
            assert text == '游戏充值时自动使用代金券'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('领取礼包')
    def test_game_gift(self, to_game_info_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        gp = GamePage(to_game_info_page, udid)
        # 2、查看领取游戏礼包
        text = gp.view_gift()
        # 3、断言
        try:
            assert text == '暂不满足领取条件' or text == '领取成功' or text == '进入游戏悬浮球内领取充值礼包哦~'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('游戏群聊')
    def test_game_group(self, to_game_info_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        gp = GamePage(to_game_info_page, udid)
        # 2、查看游戏群聊
        text = gp.view_group()
        # 3、断言
        try:
            assert text == '加入群聊'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('游戏隐私政策')
    def test_game_privacy_policy(self, to_game_info_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        gp = GamePage(to_game_info_page, udid)
        # 2、查看游戏隐私政策
        text = gp.view_privacy_policy()
        # 3、断言
        try:
            assert '游戏开发者提供' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_home_page.py
# @Author: Test-hejunrong
# @Time: 2024/6/19 10:24

import pytest
from common.base_case import BaseCase
from page_objects.Game_page import GamePage


class TestHomePage(BaseCase):
    name = "APP首页"

    @pytest.mark.run(order=52)
    @pytest.mark.home
    def test_welfare_page(self, to_home_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入首页
        gp = GamePage(to_home_page)
        # 2、进入648福利页面
        text = gp.enter_welfare_page()
        # 3、断言
        try:
            assert text == '我的领取'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=53)
    @pytest.mark.home
    def test_month_card_page(self, to_home_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入首页
        gp = GamePage(to_home_page)
        # 2、进入小7月卡页面
        text = gp.enter_month_card_page()
        # 3、断言
        try:
            assert text == '规则'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            gp.delay(3)
            self.logger.info('\n\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=54)
    @pytest.mark.home
    def test_first_publish_page(self, to_home_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入首页
        gp = GamePage(to_home_page)
        # 2、进入今日首发页面
        text = gp.enter_first_publish_page()
        # 3、断言
        try:
            assert text == '详情'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            gp.delay(3)
            self.logger.info('\n\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=55)
    @pytest.mark.home
    def test_group_or_live_page(self, to_home_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入首页
        gp = GamePage(to_home_page)
        # 2、进入群聊/直播页面
        text = gp.enter_group_or_live()
        # 3、断言
        try:
            assert '说点什么' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            gp.delay(3)
            self.logger.info('\n\n================<{}>测试结束================'.format(self.name))

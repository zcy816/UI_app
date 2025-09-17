# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_free_play_page.py
# @Author: Test-hejunrong
# @Time: 2025/2/21 09:48

import pytest
import allure
from common.base_case import BaseCase
from page_objects.free_play_page import FreePlayPage

@pytest.mark.free
@allure.feature('放心玩')
class TestFreePlay(BaseCase):
    name = "放心玩"

    @pytest.mark.run(order=57)
    @allure.title('查看规则')
    def test_view_rule(self, to_free_play_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入放心玩页面
        fp = FreePlayPage(to_free_play_page)
        # 2、查看规则
        text = fp.view_rule()
        # 3、断言
        try:
            assert '退还规则' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=58)
    @allure.title('去玩游戏')
    def test_go_to_play(self, to_free_play_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入放心玩页面
        fp = FreePlayPage(to_free_play_page)
        # 2、去玩游戏
        text = fp.go_to_play()
        # 3、断言
        try:
            assert text == '详情'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

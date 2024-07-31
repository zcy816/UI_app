# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_reserve.py
# @Author: Test-hejunrong
# @Time: 2024/6/17 11:24

import pytest
import allure
from common.base_case import BaseCase
from page_objects.reserve_page import ReservePage


@pytest.mark.res
@allure.feature('游戏预约功能')
class TestReserve(BaseCase):
    name = "游戏预约功能"

    @pytest.mark.run(order=39)
    @allure.title('预约游戏')
    def test_game_reserve(self, to_reserve_page2):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入首页预约页面
        rp = ReservePage(to_reserve_page2)
        # 2、预约游戏
        text = rp.reserve_game()
        # 3、断言
        try:
            assert text == '已预约'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=40)
    @allure.title('取消预约')
    def test_cancer_reserve(self, to_reserve_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入个人中心预约页面
        rp = ReservePage(to_reserve_page)
        # 2、取消预约
        text = rp.cancel_reserve()
        # 3、断言
        try:
            assert text == '去预约'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

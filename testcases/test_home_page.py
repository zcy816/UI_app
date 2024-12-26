# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_home_page.py
# @Author: Test-hejunrong
# @Time: 2024/6/19 10:24

import pytest
import allure
from common.base_case import BaseCase
from page_objects.Game_page import GamePage


@pytest.mark.home
@allure.feature('APP首页功能')
class TestHomePage(BaseCase):
    name = "APP首页功能"

    @pytest.mark.run(order=22)
    @allure.title('月卡引导')
    def test_month_card_page(self, to_home_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入首页
        gp = GamePage(to_home_page)
        # 2、查看月卡引导页
        text = gp.enter_guide_page()
        # 3、断言
        try:
            assert text == '月卡'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP首页
            gp.return_home()
            self.logger.info('\n\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=23)
    @allure.title('今日首发')
    def test_first_publish_page(self, to_home_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入首页
        gp = GamePage(to_home_page)
        # 2、查看今日首发游戏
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
            # 返回APP首页
            gp.return_home()
            self.logger.info('\n\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=24)
    @allure.title('首页搜索')
    def test_first_publish_page(self, to_home_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入首页
        gp = GamePage(to_home_page)
        # 2、搜索游戏
        text = gp.enter_search_page('三国')
        # 3、断言
        try:
            assert "三国" in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP首页
            gp.return_home()
            self.logger.info('\n\n================<{}>测试结束================'.format(self.name))

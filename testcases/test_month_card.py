# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_month_card.py
# @Author: Test-hejunrong
# @Time: 2023/9/26 10:14

import pytest
import settings
from common.base_case import BaseCase
from page_objects.navigation_page import NavigationPage
from page_objects.month_card_page import MonthCardPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.login_page import LoginPage


class TestMonthCard(BaseCase):
    name = "月卡功能"

    # 执行需要后台发送1张月卡1天
    @pytest.mark.run(order=32)
    @pytest.mark.success
    @pytest.mark.mon
    def test_rule(self, to_month_card_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、打开月卡页面
        mp = MonthCardPage(to_month_card_page)
        mp.delay(1)
        # 2、查看月卡规则页面
        text = mp.month_card_rule()
        # 3、断言
        try:
            assert text == '联系客服'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=33)
    @pytest.mark.success
    @pytest.mark.mon
    def test_exclusive(self, to_month_card_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、打开月卡页面
        mp = MonthCardPage(to_month_card_page)
        # 2、查看月卡用户兑换规则
        text = mp.exclusive()
        # 3、断言
        try:
            assert text == '我知道了'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            mp.return_home()
            # 切换账号
            np = NavigationPage(to_month_card_page)
            np.switch_navigation('我的')
            mp = MyPage(to_month_card_page)
            mp.enter_settings_page()
            sp = SettingsPage(to_month_card_page)
            sp.logout()
            mp.delay(1)
            mp.enter_login_page()
            lp = LoginPage(to_month_card_page)
            lp.user_login(**settings.TEST_USER)
            mp.enter_month_card_page()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=34)
    @pytest.mark.success
    @pytest.mark.mon
    def test_unsuited(self, to_month_card_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、打开月卡页面
        mp = MonthCardPage(to_month_card_page)
        # 2、查看普通用户不适用游戏
        text = mp.unsuited()
        # 3、断言
        try:
            assert text == '我知道了'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

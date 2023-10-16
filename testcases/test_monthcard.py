#!/anaconda3/envs/FEALPy/bin python3.8
# -*- coding: utf-8 -*-
# ---
# @Software: PyCharm
# @File: test_monthcard.py
# @Author: ---
# @Institution: --- University, ---, China
# @E-mail: ---@---.com, ---@---.edu.cn
# @Site: 
# @Time: 9月 26, 2023
# ---
import allure
import pytest

import settings
from page_objects.base_page import BasePage
from common.base_case import BaseCase
from page_objects.monthcard_page import MonthCardPage
from page_objects.my_page import MyPage
from page_objects.navigation_page import NavigationPage

class TestMonthcard(BaseCase):
    name = "月卡功能"

    # @pytest.mark.success
    def test_recommend(self, to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开月卡页面
        mcp =  MonthCardPage(to_monthcard_page)
        BasePage(self).delay(2)
        # 2、查看推荐弹窗
        text = mcp.recommend()
        # 3、断言
        try:
            assert text == '最近玩过的游戏是否可用代金券'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_rule(self, to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开月卡页面
        mcp = MonthCardPage(to_monthcard_page)
        BasePage(self).delay(2)
        # 2、查看月卡规则页面
        text1,text2 = mcp.rule()
        # 3、断言
        try:
            assert text1 == '联系客服'
            assert text2 == '我知道了'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_exclusive(self, to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开月卡页面
        mcp = MonthCardPage(to_monthcard_page)
        BasePage(self).delay(2)
        # 2、查看0.1折游戏专属券
        text = mcp.exclusive()
        # 3、断言
        try:
            assert text == '我知道了'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_unsuited(self, to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开月卡页面
        mcp = MonthCardPage(to_monthcard_page)
        BasePage(self).delay(2)
        # 2、查看月卡不适用游戏
        text = mcp.unsuited()
        # 3、断言
        try:
            assert text == '我知道了'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_voucher1(self, to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开月卡页面
        mcp = MonthCardPage(to_monthcard_page)
        BasePage(self).delay(1)
        # 2、查看6元无门槛券和代金券规则
        text1,text2 = mcp.voucher1()
        # 3、断言
        try:
            assert text1 == '代金券'
            assert text2 == '我知道了'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_voucher2(self, to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开月卡页面
        mcp = MonthCardPage(to_monthcard_page)
        BasePage(self).delay(1)
        # 2、查看月卡立返券和代金券规则
        text1,text2 = mcp.voucher2()
        # 3、断言
        try:
            assert text1 == '代金券'
            assert text2 == '我知道了'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_trade_page.py
# @Author: Test-hejunrong
# @Time: 2025/2/19 15:33

import pytest
import allure
from common.base_case import BaseCase
from page_objects.payment_page import PaymentPage
from page_objects.Trade_page import TradePage

@pytest.mark.trade
@allure.feature('交易功能')
class TestTradePage(BaseCase):
    name = "交易功能"

    @pytest.mark.run(order=68)
    @allure.title('查看规则')
    def test_role_rule(self, to_trade_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易
        tp = TradePage(to_trade_page)
        # 2、查看平台交易规则
        text = tp.view_role_rule()
        # 3、断言
        try:
            assert text == '平台交易规则'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=69)
    @allure.title('查看交易消息')
    def test_trade_message(self, to_trade_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易
        tp = TradePage(to_trade_page)
        # 2、查看交易消息
        text = tp.view_trade_message()
        # 3、断言
        try:
            assert text == '暂无私聊消息' or text == '暂无交易消息'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=70)
    @allure.title('查看成交记录')
    def test_transaction_records(self, to_trade_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易
        tp = TradePage(to_trade_page)
        # 2、查看成交记录
        text = tp.view_transaction_records()
        # 3、断言
        try:
            assert '游戏充值' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=71)
    @allure.title('小号筛选')
    def test_role_filter(self, to_trade_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易
        tp = TradePage(to_trade_page)
        # 2、小号筛选
        text = tp.filter_role()
        # 3、断言
        try:
            assert text == '小号筛选正常'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=72)
    @allure.title('求购小号')
    def test_start_ask_buy(self, to_trade_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易
        tp = TradePage(to_trade_page)
        # 2、求购小号
        text = tp.ask_buy_role()
        # 3、断言
        try:
            assert '已达上限' in text or '您有正在生效的求购信息' in text or text == '求购中'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 取消求购
            tp.cancel_ask_buy()
            # 重置筛选
            tp.enter_buy_page()
            tp.clear_filter()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=73)
    @allure.title('收藏小号')
    def test_collect_role(self, to_role_details_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入角色详情页
        tp = TradePage(to_role_details_page)
        # 2、收藏小号
        text = tp.collect_role()
        # 3、断言
        try:
            assert '收藏记录' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 取消收藏
            tp.cancel_collect_role()
            # 回到角色详情页
            tp.enter_buy_page()
            tp.clear_filter()
            tp.delay(1)
            tp.enter_role_details()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=74)
    @allure.title('购买角色')
    def test_buy_role(self, to_role_details_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入角色详情页
        tp = TradePage(to_role_details_page)
        # 2、购买角色
        text1 = tp.buy_role()
        # 3、支付流程
        pp = PaymentPage(to_role_details_page)
        pp.trade_purchase()
        pp.payment_channels()
        pp.return_app()
        pp.return_home()
        # 4、查看待支付订单
        text2 = tp.view_payment_order()
        # 5、断言
        try:
            assert text1 == '首次购买' and text2 == '待支付'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 回到角色详情页
            tp.enter_buy_page()
            tp.enter_role_details()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=75)
    @allure.title('二次购买')
    def test_second_buy(self, to_role_details_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入角色详情页
        tp = TradePage(to_role_details_page)
        # 2、二次购买
        text1 = tp.buy_role()
        # 3、支付流程
        pp = PaymentPage(to_role_details_page)
        pp.trade_purchase()
        pp.payment_channels()
        pp.return_app()
        pp.return_home()
        # 4、查看待支付订单
        text2 = tp.view_payment_order()
        # 5、断言
        try:
            assert text1 == '继续购买' and text2 == '待支付'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除第三方支付进程
            pm = PaymentPage(to_role_details_page)
            pm.clear_payment_process()
            pm.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

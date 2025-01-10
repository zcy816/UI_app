# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_payment.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:12

import pytest
import allure
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.payment_page import PaymentPage


@pytest.mark.pay
@pytest.mark.skipif(AppBasePage.get_phone_brand() == "huawei", reason='不支持鸿蒙系统')
@allure.feature('支付功能')
class TestPayment(BaseCase):
    name = "支付功能"

    # 执行需要设备安装支付渠道：微信、支付宝、云闪付
    @pytest.mark.run(order=61)
    @pytest.mark.skip(reason='支付渠道已安装')
    @allure.title('卸载重装支付插件')
    def test_reassembly_plugins(self, to_recharge_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入余额充值页面
        pm = PaymentPage(to_recharge_page)
        # 2、卸载重装微信支付插件
        text = pm.reassembly_wechat_plugins()
        # 3、断言
        try:
            assert text == '完成'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=62)
    @allure.title('余额充值')
    def test_recharge_balance(self, to_recharge_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入余额充值页面
        pm = PaymentPage(to_recharge_page)
        # 2、充值平台币(随机渠道)
        pm.balance_recharge()
        # 3、跳转支付渠道
        text = pm.payment_channels()
        # 4、断言
        try:
            assert text == '新用户注册' or text == '待支付订单' or '登录' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启APP
            pm.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=63)
    @allure.title('月卡购买')
    def test_purchase_month_card(self, to_month_card_payment):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入月卡购买页面
        pm = PaymentPage(to_month_card_payment)
        # 2、购买月卡(随机渠道)
        pm.card_purchase()
        # 3、跳转支付渠道
        text = pm.payment_channels()
        # 4、断言
        try:
            assert text == '新用户注册' or text == '待支付订单' or '登录' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启APP
            pm.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=64)
    @allure.title('云挂机续费')
    def test_cloud_onhook_purchase(self, to_cloud_onhook_payment):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入云挂机购买页面
        pm = PaymentPage(to_cloud_onhook_payment)
        # 2、购买云机(随机渠道)
        pm.card_purchase()
        # 3、跳转支付渠道
        text = pm.payment_channels()
        # 4、断言
        try:
            assert text == '新用户注册' or text == '待支付订单' or '登录' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP
            pm.return_app()
            # 清除第三方支付进程
            pm.clear_payment_process()
            pm.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=65)
    @pytest.mark.skip(reason='交易重构')
    @allure.title('交易购买')
    def test_trade_purchase(self, to_role_payment):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易支付页面
        pm = PaymentPage(to_role_payment)
        # 2、购买(随机渠道)
        pm.trade_purchase()
        # 3、跳转支付渠道
        text = pm.payment_channels()
        # 4、断言
        try:
            assert text == '新用户注册' or text == '待支付订单'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启APP
            pm.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    # 需要在指定的游戏购买过免费的开局号,该条用例为二次购买
    @pytest.mark.run(order=66)
    @pytest.mark.skip(reason='交易重构')
    @allure.title('开局号购买')
    def test_init_purchase(self, to_init_payment):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号支付页面
        pm = PaymentPage(to_init_payment)
        # 2、购买(随机渠道)
        pm.init_purchase()
        # 3、跳转支付渠道
        text = pm.payment_channels()
        # 4、断言
        try:
            assert text == '新用户注册' or text == '待支付订单'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP
            pm.return_app()
            # 清除第三方支付进程
            pm.clear_payment_process()
            pm.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

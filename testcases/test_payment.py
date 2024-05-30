# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_payment.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:12

import pytest
import settings
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.login_page import LoginPage
from page_objects.payment_page import PaymentPage


class TestPayment(BaseCase):
    name = "支付功能"

    @pytest.mark.run(order=66)
    @pytest.mark.pay
    def test_rechange_balance(self, to_recharge_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入余额充值页面
        pm = PaymentPage(to_recharge_page)
        # 2、充值平台币(随机渠道)
        pm.balance_rechange()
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
            # 重启驱动
            ab = AppBasePage(to_recharge_page)
            ab.restart_app()
            ab.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=67)
    @pytest.mark.pay
    def test_renewal_monthcard(self, to_monthcard_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡续费页面
        pm = PaymentPage(to_monthcard_payment)
        # 2、续费月卡(随机渠道)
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
            # 重启驱动
            ab = AppBasePage(to_monthcard_payment)
            ab.restart_app()
            ab.delay(3)
            # 切换账号
            np = NavigationPage(to_monthcard_payment)
            np.switch_navigation('我的')
            mp = MyPage(to_monthcard_payment)
            mp.enter_settings_page()
            sp = SettingsPage(to_monthcard_payment)
            sp.logout()
            mp.delay(1)
            mp.enter_login_page()
            lg = LoginPage(to_monthcard_payment)
            lg.login(**settings.TEST_USER)
            mp.enter_monthcard_payment()
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=68)
    @pytest.mark.pay
    def test_purchase_monthcard(self, to_monthcard_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡购买页面
        pm = PaymentPage(to_monthcard_payment)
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
            # 重启驱动
            ab = AppBasePage(to_monthcard_payment)
            ab.restart_app()
            ab.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=69)
    @pytest.mark.pay
    def test_onhook_purchase(self, to_onhook_pament):
        self.logger.info('================ {} 开始测试================')
        # 1、进入云挂机购买页面
        pm = PaymentPage(to_onhook_pament)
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
            # 重启驱动
            ab = AppBasePage(to_onhook_pament)
            ab.restart_app()
            ab.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=70)
    @pytest.mark.pay
    def test_trade_purchase(self, to_role_payment):
        self.logger.info('================ {} 开始测试================')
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
            # 重置驱动
            ab = AppBasePage(to_role_payment)
            ab.restart_app()
            ab.delay(3)
            self.logger.info('================ {} 测试结束================')

    # 需要在指定的游戏购买过免费的开局号,该条用例为二次购买
    @pytest.mark.run(order=71)
    @pytest.mark.pay
    def test_init_purchase(self, to_init_payment):
        self.logger.info('================ {} 开始测试================')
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
            # 清除第三方支付进程
            ab = AppBasePage(to_init_payment)
            ab.clear_channels()
            ab.delay(1)
            # 清除APP缓存
            ab.return_home()
            np = NavigationPage(to_init_payment)
            np.switch_navigation('我的')
            mp = MyPage(to_init_payment)
            mp.enter_settings_page()
            sp = SettingsPage(to_init_payment)
            sp.clear_cache()
            self.logger.info('================ {} 测试结束================')

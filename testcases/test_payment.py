# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_payment.py
# @Author:hejunrong
# @Time : 2023/11/6 20:12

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

    @pytest.mark.run(order=69)
    @pytest.mark.pay
    def test_rechange_unionpay(self, to_recharge_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入余额充值页面
        pp = PaymentPage(to_recharge_page)
        pp.delay(3)
        # 2、充值平台币(银联在线)
        text = pp.balance_rechange_unionpay()
        # 3、断言
        try:
            assert text == '新用户注册'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            pp.close_unionpay()
            pp.close_resultpage()
            pp.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=70)
    @pytest.mark.pay
    def test_rechange_alipay(self, to_recharge_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入余额充值页面
        pp = PaymentPage(to_recharge_page)
        pp.delay(3)
        # 2、充值平台币(支付宝)
        text = pp.balance_rechange_alipay()
        # 3、断言
        try:
            assert text == "待支付订单"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP，清理第三方支付进程
            ab = AppBasePage(to_recharge_page)
            ab.clear_payment()
            pp.close_resultpage()
            pp.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=71)
    @pytest.mark.pay
    def test_rechange_wechatpay(self, to_recharge_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入余额充值页面
        pp = PaymentPage(to_recharge_page)
        pp.delay(3)
        # 2、充值平台币(微信支付)
        text = pp.balance_rechange_wechatpay()
        # 3、断言
        try:
            assert "登录" in text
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

    @pytest.mark.run(order=72)
    @pytest.mark.pay
    def test_renewal_unionpay(self, to_monthcard_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡续费页面
        pp = PaymentPage(to_monthcard_payment)
        # 2、续费月卡(银联在线)
        text = pp.renewalcard_unionpay()
        pp.delay(5)
        # 3、断言
        try:
            assert text == "新用户注册"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            pp.close_unionpay()
            pp.close_resultpage()
            pp.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=73)
    @pytest.mark.pay
    def test_renewal_alipay(self, to_monthcard_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡续费页面
        pp = PaymentPage(to_monthcard_payment)
        # 2、续费月卡(支付宝)
        text = pp.renewalcard_alipay()
        # 3、断言
        try:
            assert text == "待支付订单"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP，清理第三方支付进程
            ab = AppBasePage(to_monthcard_payment)
            ab.clear_payment()
            pp.close_resultpage()
            pp.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=74)
    @pytest.mark.pay
    def test_renewal_wechatpay(self, to_monthcard_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡续费页面
        pp = PaymentPage(to_monthcard_payment)
        # 2、续费月卡(微信支付)
        text = pp.renewalcard_wechatpay()
        # 3、断言
        try:
            assert "登录" in text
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
            lp = LoginPage(to_monthcard_payment)
            lp.login(**settings.TEST_USER)
            mp.enter_monthcard_payment()
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=75)
    @pytest.mark.pay
    def test_buycard_unionpay(self, to_monthcard_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡购买页面
        pp = PaymentPage(to_monthcard_payment)
        # 2、购买月卡(银联在线)
        text = pp.buycard_unionpay()
        # 3、断言
        try:
            assert text == "新用户注册"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            pp.close_unionpay()
            pp.close_resultpage()
            pp.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=76)
    @pytest.mark.pay
    def test_buycard_alipay(self, to_monthcard_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡购买页面
        pp = PaymentPage(to_monthcard_payment)
        # 2、购买月卡(支付宝)
        text = pp.buycard_alipay()
        # 3、断言
        try:
            assert text == "待支付订单"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP，清理第三方支付进程
            ab = AppBasePage(to_monthcard_payment)
            ab.clear_payment()
            pp.close_resultpage()
            pp.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=77)
    @pytest.mark.pay
    def test_buycard_wechatpay(self, to_monthcard_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡购买页面
        pp = PaymentPage(to_monthcard_payment)
        # 2、购买月卡(微信支付)
        text = pp.buycard_wechatpay()
        # 3、断言
        try:
            assert "登录" in text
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

    @pytest.mark.run(order=78)
    @pytest.mark.pay
    def test_initaccount_unionpay(self, to_initaccount_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入开局号支付页面
        pp = PaymentPage(to_initaccount_payment)
        # 2、购买(银联在线)
        text = pp.initaccount_unionpay()
        # 3、断言
        try:
            assert text == "新用户注册"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            pp.close_unionpay()
            pp.close_resultpage()
            pp.delay(1)
            pp.check_initpage()
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=79)
    @pytest.mark.pay
    def test_initaccount_alipay(self, to_initaccount_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入开局号支付页面
        pp = PaymentPage(to_initaccount_payment)
        # 2、购买(支付宝)
        text = pp.initaccount_alipay()
        # 3、断言
        try:
            assert text == "待支付订单"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重置驱动
            ab = AppBasePage(to_initaccount_payment)
            ab.restart_app()
            ab.delay(3)
            # 切换账号
            np = NavigationPage(to_initaccount_payment)
            np.switch_navigation('我的')
            mp = MyPage(to_initaccount_payment)
            mp.enter_settings_page()
            sp = SettingsPage(to_initaccount_payment)
            sp.logout()
            mp.delay(1)
            mp.enter_login_page()
            lp = LoginPage(to_initaccount_payment)
            lp.login(**settings.TEST_USER2)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=80)
    @pytest.mark.pay
    def test_trade_unionpay(self, to_role_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入交易支付页面
        pp = PaymentPage(to_role_payment)
        # 2、购买(银联在线)
        text = pp.trade_unionpay()
        # 3、断言
        try:
            assert text == "新用户注册"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            pp.close_unionpay()
            pp.close_resultpage()
            pp.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=81)
    @pytest.mark.pay
    def test_trade_alipay(self, to_role_payment):
        self.logger.info('================ {} 开始测试================')
        # 1、进入交易支付页面
        pp = PaymentPage(to_role_payment)
        # 2、购买(支付宝)
        text = pp.trade_alipay()
        # 3、断言
        try:
            assert text == "待支付订单"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除第三方支付进程
            ab = AppBasePage(to_role_payment)
            ab.clear_payment()
            ab.delay(1)
            # 清除APP缓存
            ab.return_home()
            np = NavigationPage(to_role_payment)
            np.switch_navigation('我的')
            mp = MyPage(to_role_payment)
            mp.enter_settings_page()
            sp = SettingsPage(to_role_payment)
            sp.clear_cache()
            self.logger.info('================ {} 测试结束================')

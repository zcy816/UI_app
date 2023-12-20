# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_payment.py
# @Author:hejunrong
# @Time : 2023/11/6 20:12

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.payment_page import PaymentPage

class TestPayment(BaseCase):
    name = "支付功能"


    @pytest.mark.payment
    def test_balance_rechange(self,to_recharge_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入余额充值页面
        pp = PaymentPage(to_recharge_page)
        # 2、充值平台币
        pp.balance_rechange()
        # 3、断言
        try:
            assert pp.get_toast_msg() == "正在唤起支付宝支付" or "正在唤起银联支付" or "正在唤起微信支付"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            abp = AppBasePage(to_recharge_page)
            abp.restart_app()
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.payment
    def test_monthcard_Alipay(self,to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡页面
        pp = PaymentPage(to_monthcard_page)
        # 2、购买月卡--支付宝
        text = pp.monthcard_Alipay()
        # 3、断言
        try:
            assert text == "待支付订单"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.payment
    def test_monthcard_UnionPay(self,to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡页面
        pp = PaymentPage(to_monthcard_page)
        # 2、购买月卡--银联在线
        text = pp.monthcard_UnionPay()
        # 3、断言
        try:
            assert text == "新用户注册"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.payment
    def test_monthcard_WechatPay(self,to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡页面
        pp = PaymentPage(to_monthcard_page)
        # 2、购买月卡--微信支付
        text = pp.monthcard_WechatPay()
        # 3、断言
        try:
            assert text == "同意并登录"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.payment
    def test_monthcard_renewal_Alipay(self,to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡页面
        pp = PaymentPage(to_monthcard_page)
        # 2、续费月卡--支付宝
        text = pp.monthcard_renewal_Alipay()
        # 3、断言
        try:
            assert text == "待支付订单"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.payment
    def test_monthcard_renewal_UnionPay(self,to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡页面
        pp = PaymentPage(to_monthcard_page)
        # 2、续费月卡--银联在线
        text = pp.monthcard_renewal_UnionPay()
        # 3、断言
        try:
            assert text == "新用户注册"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.payment
    def test_monthcard_renewal_WechatPay(self,to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡页面
        pp = PaymentPage(to_monthcard_page)
        # 2、续费月卡--微信支付
        text = pp.monthcard_renewal_WechatPay()
        # 3、断言
        try:
            assert text == "同意并登录"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.payment
    def test_trade_Alipay(self,to_role_details_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入回收购买页面
        pp = PaymentPage(to_role_details_page)
        # 2、跳转支付页面
        pp.trade_buy()
        # 3、支付宝付费
        text = pp.trade_Alipay()
        # 4、断言
        try:
            assert text == "待支付订单"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.payment
    def test_trade_UnionPay(self,to_role_details_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入回收购买页面
        pp = PaymentPage(to_role_details_page)
        # 2、跳转支付页面
        pp.trade_buy()
        # 3、银联在线
        text = pp.trade_UnionPay()
        # 4、断言
        try:
            assert text == "新用户注册"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.payment
    def test_init_account_free(self,to_init_account_details_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入开局号页面
        pp = PaymentPage(to_init_account_details_page)
        # 2、跳转支付页面
        pp.init_account_buy()
        # 3、首次购买免费
        pp.init_account_free()
        # 4、断言
        try:
            assert pp.get_toast_msg() == "支付成功"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.payment
    def test_init_account_UnionPay(self,to_init_account_details_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入开局号页面
        pp = PaymentPage(to_init_account_details_page)
        # 2、跳转支付页面
        pp.init_account_buy()
        # 3、二次购买--银联在线
        text = pp.init_account_UnionPay()
        # 4、断言
        try:
            assert text == "新用户注册"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.payment
    def test_init_account_Alipay(self,to_init_account_details_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入开局号页面
        pp = PaymentPage(to_init_account_details_page)
        # 2、跳转支付页面
        pp.init_account_buy()
        # 3、二次购买--支付宝
        text = pp.init_account_Alipay()
        # 4、断言
        try:
            assert text == "待支付订单"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

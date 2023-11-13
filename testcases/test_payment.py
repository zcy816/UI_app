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
            assert text == "去支付宝付款"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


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

@pytest.mark.run(order=18)
@pytest.mark.pay
@pytest.mark.skipif(AppBasePage.get_phone_brand() == "huawei", reason='不支持鸿蒙系统')
@allure.feature('支付功能')
class TestPayment(BaseCase):
    name = "支付功能"

    # 执行需要设备安装支付渠道：微信、支付宝、云闪付
    @allure.title('安装微信支付插件')
    def test_install_plugin(self, to_recharge_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入余额充值页面
        pm = PaymentPage(to_recharge_page)
        # 2、安装微信支付插件
        text = pm.reassembly_wechat_plugins()
        # 3、断言
        try:
            assert text == '跳转成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP
            pm.return_app()
            pm.return_once()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('微信支付插件更新')
    def test_update_plugin(self, to_recharge_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入余额充值页面
        pm = PaymentPage(to_recharge_page)
        # 2、微信支付插件更新
        text = pm.update_wechat_plugins()
        # 3、断言
        try:
            assert text == '跳转成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP
            pm.return_app()
            pm.return_once()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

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
            assert text == '新用户注册' or text == '待支付订单' or text == '跳转成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启APP
            pm.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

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
            assert text == '新用户注册' or text == '待支付订单' or text == '跳转成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('云挂机购买')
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
            assert text == '新用户注册' or text == '待支付订单' or text == '跳转成功'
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

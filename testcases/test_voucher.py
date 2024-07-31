# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_voucher.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:15

import pytest
import allure
from common.base_case import BaseCase
from page_objects.voucher_page import VoucherPage


@pytest.mark.vou
@allure.feature('代金券页面')
class TestVoucher(BaseCase):
    name = "代金券页面"

    @pytest.mark.run(order=25)
    @allure.title('查看已使用的代金券')
    def test_had_used(self, to_vouchers_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入代金券页面
        vp = VoucherPage(to_vouchers_page)
        # 2、查看已使用代金券
        vp.had_used()
        # 3、断言
        try:
            assert vp.check_voucher() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=26)
    @allure.title('查看已过期的代金券')
    def test_had_expired(self, to_vouchers_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入代金券页面
        vp = VoucherPage(to_vouchers_page)
        # 2、查看已过期代金券
        vp.had_expired()
        # 3、断言
        try:
            assert vp.check_voucher() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=27)
    @allure.title('查看待使用的代金券')
    def test_not_used(self, to_vouchers_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入代金券页面
        vp = VoucherPage(to_vouchers_page)
        # 2、查看待使用代金券
        vp.not_used()
        # 3、断言
        try:
            assert vp.check_voucher() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            vp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=28)
    @allure.title('月卡页面查看已使用的代金券')
    def test_had_used2(self, to_vouchers_page2):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入月卡代金券页面
        vp = VoucherPage(to_vouchers_page2)
        # 2、查看已使用的代金券
        vp.had_used()
        # 3、断言
        try:
            assert vp.check_voucher() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=29)
    @allure.title('月卡页面查看已过期的代金券')
    def test_had_expired2(self, to_vouchers_page2):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入月卡代金券页面
        vp = VoucherPage(to_vouchers_page2)
        # 2、查看已过期的代金券
        vp.had_expired()
        # 3、断言
        try:
            assert vp.check_voucher() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=30)
    @allure.title('月卡页面查看待使用的代金券')
    def test_not_used2(self, to_vouchers_page2):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入月卡代金券页面
        vp = VoucherPage(to_vouchers_page2)
        # 2、查看待使用的代金券
        vp.not_used()
        # 3、断言
        try:
            assert vp.check_voucher() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=31)
    @allure.title('查看代金券规则')
    def test_voucher_rule(self, to_vouchers_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入代金券页面
        vp = VoucherPage(to_vouchers_page)
        # 2、查看代金券规则
        text = vp.voucher_rule()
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

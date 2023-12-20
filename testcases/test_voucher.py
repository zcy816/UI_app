# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_voucher.py
# @Author:hejunrong
# @Time : 2023/11/6 20:15

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.voucher_page import VoucherPage

class TestVoucher(BaseCase):
    name = "代金券页面"

    @pytest.mark.run(order=15)
    @pytest.mark.voucher
    def test_monthcard_voucher(self, monthcard_to_vouchers_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡代金券页面
        vp = VoucherPage(monthcard_to_vouchers_page)
        # 2、查看代金券
        text = vp.voucher()
        # 3、断言
        try:
            assert text == '代金券'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重置驱动
            ab = AppBasePage(monthcard_to_vouchers_page)
            ab.restart_app()
            ab.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=16)
    @pytest.mark.voucher
    def test_voucher(self,to_vouchers_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入代金券页面
        vp = VoucherPage(to_vouchers_page)
        # 2、查看代金券
        text = vp.voucher()
        # 3、断言
        try:
            assert text == '代金券'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=17)
    @pytest.mark.voucher
    def test_voucher_rule(self, to_vouchers_page):
        self.logger.info('================ {} 开始测试================')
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
            self.logger.info('================ {} 测试结束================')
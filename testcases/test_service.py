# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_service.py
# @Author:hejunrong
# @Time: 2023/10/11

import allure
import pytest
import settings
from page_objects.base_page import BasePage
from common.base_case import BaseCase
from page_objects.service_page import ServicePage
from page_objects.my_page import MyPage
from page_objects.navigation_page import NavigationPage
from common.excel_handler import ExcelHandle

S_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'service_success_cases')
F_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'service_fail_cases')

class TestService(BaseCase):
    name = "客服功能"

    # @pytest.mark.success
    def test_robot(self, to_service_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开客服页面
        sp = ServicePage(to_service_page)
        # 2、查看机器人对话
        text = sp.robot()
        # 3、断言
        try:
            assert text == '热门问题'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_input(self, to_service_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开客服页面
        sp = ServicePage(to_service_page)
        # 2、输入111111，查看自提工单
        text1,text2 = sp.input()
        # 3、断言
        try:
            assert text1 == '有用'
            assert text2 == '没用'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_contact(self, to_service_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开客服页面
        sp = ServicePage(to_service_page)
        BasePage(self).delay(3)
        # 2、点击联系人工客服
        text = sp.contact()
        # 3、断言
        try:
            assert text == '取消排队'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_schedule(self, to_service_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开客服页面
        sp = ServicePage(to_service_page)
        # 2、点击处理进度查询
        text = sp.schedule()
        # 3、断言
        try:
            assert text == '反馈记录'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_purchasere(self, to_service_page):
        self.logger.info('================ {} 开始测试================')
        # 1、打开客服页面
        sp = ServicePage(to_service_page)
        # 2、购买充值问题
        text = sp.purchasere()
        # 3、断言
        try:
            assert text == '请选择您要咨询的问题：'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')
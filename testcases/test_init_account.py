# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_init_account.py
# @Author:hejunrong
# @Time : 2023/11/6 20:13

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.init_account_page import InitAccountPage

class TestInitAccount(BaseCase):
    name = "开局号"

    @pytest.mark.run(order=24)
    @pytest.mark.init
    def test_switch_district(self,to_init_account_list_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_account_list_page)
        # 2、游戏区服筛选
        text1,text2 = iap.switch_district()
        # 3、断言
        try:
            assert text1 != text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=25)
    @pytest.mark.init
    def test_switch_role(self,to_init_account_list_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_account_list_page)
        # 2、角色分类筛选
        text1,text2 = iap.switch_role()
        # 3、断言
        try:
            assert text1 != text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=26)
    @pytest.mark.init
    def test_rule_description(self,to_init_account_list_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_account_list_page)
        # 2、查看规则说明
        text1 = iap.rule_description()
        text2 = "未成年用户"
        # 3、断言
        try:
            assert text2 in text1
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=27)
    @pytest.mark.init
    def test_list_remind(self,to_init_account_list_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_account_list_page)
        # 2、添加上架提醒
        text1 = iap.list_remind()
        text2 = "新服开服时，对老区服设置的提醒将不再生效"
        # 3、断言
        try:
            assert text1 == text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=28)
    @pytest.mark.init
    def test_delete_remind(self,to_init_account_list_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_account_list_page)
        # 2、删除上架提醒
        text1 = iap.delete_remind()
        text2 = "您还没有添加上架提醒"
        # 3、断言
        try:
            assert text1 == text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')
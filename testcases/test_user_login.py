# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/16 17:48
# Author:xiaobin
# File:test_user_login.py
# Software:PyCharm

import pytest
import settings
from common.base_case import BaseCase
from page_objects.login_page import LoginPage
from page_objects.My_page import MyPage
from common.excel_handler import ExcelHandle
from page_objects.settings_page import SettingsPage

F1_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'user_fail_cases1')
F2_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'user_fail_cases2')
T1_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'phone_success_cases')
T2_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'user_success_cases')


class TestUserLogin(BaseCase):
    name = '账号密码登录'

    @pytest.mark.run(order=4)
    @pytest.mark.fail
    @pytest.mark.user
    @pytest.mark.parametrize('case', F1_cases)
    def test_user_f1(self, case, to_login_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入登录页面
        lg = LoginPage(to_login_page)
        # 2、账号密码登录
        lg.user_login(**eval(case['request_data']))
        # 3、断言
        try:
            assert case['error_msg'] in lg.get_toast_msg()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=5)
    @pytest.mark.success
    @pytest.mark.user
    @pytest.mark.parametrize('case', T1_cases)
    def test_phone_login(self, case, to_login_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入登录页面
        lg = LoginPage(to_login_page)
        # 2、手机号密码登录
        lg.user_login(**eval(case['request_data']))
        # 3、断言
        mp = MyPage(to_login_page)
        try:
            assert case['nick_name'] == mp.get_nick_name()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=6)
    @pytest.mark.user
    @pytest.mark.parametrize('case', T1_cases)
    def test_phone_auto(self, case, to_my_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我的页面
        mp = MyPage(to_my_page)
        # 2、断言
        try:
            assert case['nick_name'] == mp.get_nick_name()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 退出登录，回到登录页面
            mp.enter_settings_page()
            sp = SettingsPage(to_my_page)
            sp.logout()
            mp.enter_login_page()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=7)
    @pytest.mark.fail
    @pytest.mark.user
    @pytest.mark.parametrize('case', F2_cases)
    def test_user_f2(self, case, to_login_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入登录页面
        lg = LoginPage(to_login_page)
        # 2、账号密码登录
        lg.user_login(**eval(case['request_data']))
        # 3、断言
        try:
            assert case['error_msg'] in lg.get_toast_msg()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=8)
    @pytest.mark.success
    @pytest.mark.user
    @pytest.mark.parametrize('case', T2_cases)
    def test_user_login(self, case, to_login_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、登录
        lg = LoginPage(to_login_page)
        # 2、账号密码登录
        lg.user_login(**eval(case['request_data']))
        # 3、断言
        mp = MyPage(to_login_page)
        try:
            assert case['nick_name'] == mp.get_nick_name()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=9)
    @pytest.mark.user
    @pytest.mark.skip(reason="设备无手机卡")
    @pytest.mark.parametrize('case', T1_cases)
    def test_user_auto(self, case, to_my_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我的页面
        mp = MyPage(to_my_page)
        # 2、断言
        try:
            assert case['nick_name'] == mp.get_nick_name()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 退出登录，回到登录页面
            mp.enter_settings_page()
            sp = SettingsPage(to_my_page)
            sp.logout()
            mp.enter_login_page()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

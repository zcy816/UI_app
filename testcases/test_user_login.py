# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/16 17:48
# Author:Test-hejunrong
# File:test_user_login.py
# Software:PyCharm

import pytest
import allure
import settings
from common.base_case import BaseCase
from page_objects.login_page import LoginPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.navigation_page import NavigationPage
from common.excel_handler import ExcelHandle

F1_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'user_fail_cases1')
F2_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'user_fail_cases2')
U_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'user_success_cases')


@pytest.mark.user
@allure.feature('账号密码登录')
class TestUserLogin(BaseCase):
    name = '账号密码登录'

    @pytest.mark.run(order=6)
    @pytest.mark.fail
    @pytest.mark.parametrize('case', F1_cases)
    @allure.title('账号密码登录失败')
    @allure.description('输入错误的账号密码，尝试登录')
    def test_user_login_f1(self, case, to_login_page):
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

    @pytest.mark.run(order=7)
    @pytest.mark.success
    @pytest.mark.parametrize('case', U_cases[1:2], ids=[case['title'] for case in U_cases[1:2]])
    @allure.title('手机号密码登录成功')
    @allure.description('输入正确的手机号密码，登录')
    def test_user_phone_login(self, case, to_login_page):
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
            # 重启APP
            lg.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=8)
    @pytest.mark.parametrize('case', U_cases[1:2], ids=[case['title'] for case in U_cases[1:2]])
    @allure.title('手机号密码自动登录')
    @allure.description('手机号密码登录成功后，重新打开APP自动登录')
    def test_user_phone_auto(self, case, to_my_page):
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
            mp.enter_settings_drawer()
            sp = SettingsPage(to_my_page)
            sp.logout()
            mp.enter_login_page()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=9)
    @pytest.mark.fail
    @pytest.mark.parametrize('case', F2_cases)
    @allure.title('账号密码登录失败')
    @allure.description('输入错误的账号密码，尝试登录')
    def test_user_login_f2(self, case, to_login_page):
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

    @pytest.mark.run(order=10)
    @pytest.mark.success
    @pytest.mark.parametrize('case', U_cases[:1], ids=[case['title'] for case in U_cases[:1]])
    @allure.title('账号密码登录成功')
    @allure.description('输入正确的账号密码，登录')
    def test_user_login_s(self, case, to_login_page):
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
            # 重启APP
            lg.restart_app()
            np = NavigationPage(to_login_page)
            np.switch_navigation('我的')
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=11)
    @pytest.mark.parametrize('case', U_cases[:1], ids=[case['title'] for case in U_cases[:1]])
    @allure.title('账号密码自动登录')
    @allure.description('账户密码登录成功后，重新打开APP自动登录')
    def test_user_login_auto(self, case, to_my_page):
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
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

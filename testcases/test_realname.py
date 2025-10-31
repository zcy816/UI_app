# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_realname.py
# @Author: Test-hejunrong
# @Time: 2025/10/16 19:47

import pytest
import allure
import settings
from common.base_case import BaseCase
from page_objects.navigation_page import NavigationPage
from page_objects.login_page import LoginPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.cloud_page import CloudPage
from page_objects.Game_page import GamePage
from page_objects.realname_page import Authentication
from common.excel_handler import ExcelHandle

U_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'special_account_data')
G_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'game_name_data')
S_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'realname_success_cases')
F_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'realname_fail_cases')
U_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'user_success_cases')

@pytest.mark.run(order=9)
@pytest.mark.real
@allure.feature('实名认证/防沉迷')
class TestAuthentication(BaseCase):
    name = "实名认证/防沉迷"

    @allure.title('云游戏拦截')
    @allure.description('未成年帐号云玩拦截')
    def test_cloud_interception(self, to_login_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、登录未成年账号
        lg = LoginPage(to_login_page, udid)
        lg.user_login(**eval([row for row in U_data if row.get('title') == '未成年帐号'][0]['request_data']))
        # 2、进入云游戏详情页
        np = NavigationPage(to_login_page, udid)
        np.switch_navigation('游戏')
        gp = GamePage(to_login_page, udid)
        gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '云游戏'][0]['request_data']))
        # 3、点击云玩
        cp = CloudPage(to_login_page, udid)
        toast = cp.cloud_game_interception()
        # 4、断言
        try:
            assert '未成年人' in toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP首页
            cp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('h5游戏拦截')
    @allure.description('未成年帐号h5游戏拦截')
    def test_h5_interception(self, to_h5_game_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入h5游戏详情页
        gp = GamePage(to_h5_game_page, udid)
        # 2、点击开始游戏
        toast = gp.h5_game_interception()
        # 3、断言
        try:
            assert '未成年人' in toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP首页
            gp.return_home()
            # 退出登录
            np = NavigationPage(to_h5_game_page, udid)
            np.switch_navigation('我的')
            mp = MyPage(to_h5_game_page, udid)
            mp.enter_settings_drawer()
            sp = SettingsPage(to_h5_game_page, udid)
            sp.logout()
            # 登录未实名账号
            mp.enter_login_page()
            lg = LoginPage(to_h5_game_page, udid)
            lg.user_login(**eval([row for row in U_data if row.get('title') == '未实名帐号'][0]['request_data']))
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('云游戏认证')
    @allure.description('输入正确的姓名，错误的身份证号码，进行实名认证')
    @pytest.mark.parametrize('case', F_cases[:1], ids=[case['title'] for case in F_cases[:1]])
    def test_cloud_authentication(self, case, to_cloud_details_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入实名认证页面
        ac = Authentication(to_cloud_details_page, udid)
        ac.go_to_authentication_page()
        ac.delay(1)
        # 2、实名认证
        text = ac.realname_authentication(**eval(case['request_data']))
        # 3、断言
        try:
            assert case['error_msg'] in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('云游戏认证2')
    @allure.description('输入错误的姓名，正确的身份证号码，进行实名认证')
    @pytest.mark.parametrize('case', F_cases[1:2], ids=[case['title'] for case in F_cases[1:2]])
    def test_cloud_authentication2(self, case, to_cloud_details_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入云游戏详情页
        ac = Authentication(to_cloud_details_page, udid)
        # 2、进入实名认证页面
        ac.go_to_authentication_page()
        ac.delay(1)
        # 3、实名认证
        text = ac.realname_authentication(**eval(case['request_data']))
        # 4、断言
        try:
            assert case['error_msg'] in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            ac.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('月卡购买认证')
    @allure.description('输入正确的姓名，错误的身份证号码，进行实名认证')
    @pytest.mark.parametrize('case', F_cases[:1], ids=[case['title'] for case in F_cases[:1]])
    def test_monthcard_authentication(self, case, to_month_card_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入月卡购买页面
        ac = Authentication(to_month_card_page, udid)
        # 2、进入实名认证页面
        ac.go_to_authentication_page()
        ac.delay(1)
        # 3、实名认证
        text = ac.realname_authentication(**eval(case['request_data']))
        # 4、断言
        try:
            assert case['error_msg'] in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('月卡购买认证2')
    @allure.description('输入错误的姓名，正确的身份证号码，进行实名认证')
    @pytest.mark.parametrize('case', F_cases[1:2], ids=[case['title'] for case in F_cases[1:2]])
    def test_monthcard_authentication2(self, case, to_month_card_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入月卡购买页面
        ac = Authentication(to_month_card_page, udid)
        # 2、进入实名认证页面
        ac.go_to_authentication_page()
        ac.delay(1)
        # 3、实名认证
        text = ac.realname_authentication(**eval(case['request_data']))
        # 4、断言
        try:
            assert case['error_msg'] in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            ac.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('设置页面认证')
    @allure.description('输入正确的姓名，错误的身份证号码，进行实名认证')
    @pytest.mark.parametrize('case', F_cases[:1], ids=[case['title'] for case in F_cases[:1]])
    def test_setting_authentication(self, case, to_authentication_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入实名认证页面
        ac = Authentication(to_authentication_page, udid)
        ac.delay(1)
        # 2、实名认证
        text = ac.realname_authentication(**eval(case['request_data']))
        # 3、断言
        try:
            assert case['error_msg'] in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('设置页面认证2')
    @allure.description('输入错误的姓名，正确的身份证号码，进行实名认证')
    @pytest.mark.parametrize('case', F_cases[1:2], ids=[case['title'] for case in F_cases[1:2]])
    def test_setting_authentication2(self, case, to_authentication_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入实名认证页面
        ac = Authentication(to_authentication_page, udid)
        ac.delay(1)
        # 2、实名认证
        text = ac.realname_authentication(**eval(case['request_data']))
        # 3、断言
        try:
            assert case['error_msg'] in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            ac.return_home()
            # 退出登录
            np = NavigationPage(to_authentication_page, udid)
            np.switch_navigation('我的')
            mp = MyPage(to_authentication_page, udid)
            mp.enter_settings_drawer()
            sp = SettingsPage(to_authentication_page, udid)
            sp.logout()
            mp.delay(1)
            mp.enter_login_page()
            lg = LoginPage(to_authentication_page, udid)
            lg.user_login(**eval([row for row in U_cases if row.get('title') == '账号密码登录'][0]['request_data']))
            lg.delay(2)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

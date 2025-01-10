# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/25 19:01
# Author:xiaobin
# File:test_code_login.py
# Software:PyCharm

import pytest
import allure
import settings
from common.base_case import BaseCase
from common.excel_handler import ExcelHandle
from page_objects.login_page import LoginPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.base_page import BasePage
from page_objects.base_page import AppBasePage
from appium.webdriver.common.mobileby import MobileBy
from selenium.common.exceptions import TimeoutException

T_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'user_success_cases')
F_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'phone_fail_cases')
C_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'code_fail_cases')


@pytest.mark.code
@pytest.mark.skipif(AppBasePage.get_sim_state() != "loaded", reason="设备无手机卡")
@allure.feature('手机验证码登录')
class TestCodeLogin(BaseCase):
    name = '手机验证码登录'

    @pytest.mark.run(order=2)
    @pytest.mark.fail
    @pytest.mark.parametrize('case', F_cases)
    @allure.title('手机号校验失败')
    @allure.description("输入异常的手机号码，尝试发送验证码")
    def test_phone_login_f(self, case, to_login_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入登录页面
        lg = LoginPage(to_login_page)
        # 2、手机号校验
        lg.phone_login(**eval(case['request_data']))
        # 3、断言
        try:
            assert case['error_msg'] in lg.get_toast_msg()
        except Exception as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            bs = BasePage(to_login_page)
            if bs.wait(MobileBy.XPATH, '//android.widget.TextView[@text="登录需知"]'):
                bs.driver.find_element(MobileBy.ID, 'com.smwl.x7market:id/login_protocol_cancel_tv').click()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=3)
    @pytest.mark.fail
    @pytest.mark.parametrize('case', C_cases)
    @allure.title('验证码校验失败')
    @allure.description("输入异常的验证码，尝试登录")
    def test_code_login_f(self, case, to_login_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入登录页面
        lg = LoginPage(to_login_page)
        lg.phone_login(**settings.TEST_PHONE)
        # 2、验证码校验
        lg.code_login(**eval(case['request_data']))
        # 2、断言
        try:
            assert case['error_msg'] in lg.get_toast_msg()
        except Exception as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=4)
    @pytest.mark.success
    @pytest.mark.parametrize('case', T_cases[1:2], ids=[str(T_cases[1])])
    @allure.title('验证码校验成功')
    def test_code_login_s(self, case, to_login_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入登录页面
        lg = LoginPage(to_login_page)
        # 2、验证码登录
        try:
            lg.code_login(lg.get_code())
        except TimeoutException:
            lg.driver.press_keycode(4)
            lg.driver.find_element(MobileBy.ID, 'com.smwl.x7market:id/login_protocol_know_tv').click()
            lg.code_login(lg.get_code())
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

    @pytest.mark.run(order=5)
    @pytest.mark.parametrize('case', T_cases[1:2], ids=[str(T_cases[1])])
    @allure.title('验证码自动登录')
    @allure.description("验证码登录后，重新打开APP自动登录")
    def test_code_login_auto(self, case, to_my_page):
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

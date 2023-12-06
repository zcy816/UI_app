# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/25 19:01
# Author:xiaobin
# File:test_phone_login.py
# Software:PyCharm

import allure
import pytest

import settings
from common.base_case import BaseCase
from page_objects.login_page import LoginPage
from page_objects.My_page import MyPage
from common.excel_handler import ExcelHandle
from page_objects.base_page import BasePage
from page_objects.settings_page import SettingsPage
from appium.webdriver.common.mobileby import MobileBy

F_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'phone_fail_cases')
F_code_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'code_fail_cases')


class TestLogin_P(BaseCase):
    name = '手机验证码登录'

    @pytest.mark.run(order=6)
    @pytest.mark.fail
    @pytest.mark.parametrize('case', F_cases)
    def test_phone_login_F(self, case, to_login_page):
        self.logger.info('================ {} 开始测试================'.format(self.name))
        # 1、登录
        lp = LoginPage(to_login_page)
        lp.mobilephone_login(**eval(case['request_data']))
        # 2、断言
        try:
            assert case['error_msg'] in lp.get_toast_msg()
        except Exception as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            bs = BasePage(to_login_page)
            if bs.wait(MobileBy.XPATH, '//android.widget.TextView[@text="登录需知"]'):
                bs.driver.find_element(MobileBy.ID, 'com.smwl.x7market:id/login_protocol_cancel_tv').click()
            else:
                pass
            self.logger.info('================ {} 测试结束================'.format(self.name))

    @pytest.mark.run(order=7)
    @pytest.mark.fail
    @pytest.mark.parametrize('case', F_code_cases)
    def test_code_login(self, case, to_login_page):
        # 1、登录
        lg = LoginPage(to_login_page)
        lg.mobilephone_login(**settings.TEST_PHONE)
        lg.code_login(**eval(case['request_data']))
        # 2、断言
        try:
            assert case['error_msg'] in lg.get_toast_msg()
        except Exception as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))

    @pytest.mark.run(order=5)
    @pytest.mark.success
    def test_phone_login_P(self, to_login_page):
        #1、登录
        lp = LoginPage(to_login_page)
        lp.mobilephone_login(**settings.TEST_PHONE)
        try:
            lp.code_login(lp.get_code())
        except Exception as e:
            lp.driver.press_keycode(4)
            lp.driver.find_element(MobileBy.ID, 'com.smwl.x7market:id/login_protocol_know_tv').click()
            lp.code_login(lp.get_code())

        mp = MyPage(to_login_page)
        try:
            assert mp.get_nick_name() != ' '
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            mp.enter_settings_page()
            sp = SettingsPage(to_login_page)
            sp.logout()
            mp.enter_login_page()
            self.logger.info('================ {} 测试结束================'.format(self.name))
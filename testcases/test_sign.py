# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_sign.py
# @Author: Test-hejunrong
# @Time: 2023/10/20 19:55

import pytest
import allure
import settings
from common.base_case import BaseCase
from page_objects.sign_page import SignPage
from page_objects.navigation_page import NavigationPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.login_page import LoginPage
from common.excel_handler import ExcelHandle

U_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'special_account_data')

@pytest.mark.run(order=8)
@pytest.mark.sign
@allure.feature('签到功能')
class TestSign(BaseCase):
    name = "签到功能"

    @allure.title('签到')
    def test_sign_s(self, to_home_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入首页
        sp = SignPage(to_home_page, udid)
        # 2、点击首页签到
        text = sp.sign_in()
        # 3、断言
        try:
            assert text == '签到成功' or text == '账号已签到'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 切换账号
            sp.return_home()
            np = NavigationPage(to_home_page, udid)
            np.switch_navigation('我的')
            mp = MyPage(to_home_page, udid)
            mp.enter_settings_drawer()
            st = SettingsPage(to_home_page, udid)
            st.logout()
            mp.delay(1)
            mp.enter_login_page()
            lg = LoginPage(to_home_page, udid)
            lg.user_login(**settings.TEST_USER)
            lg.delay(1)
            np.switch_navigation('游戏')
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('签到设备拦截')
    def test_sign_f(self, to_home_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入签到页面
        sp = SignPage(to_home_page, udid)
        # 2、点击签到按钮
        text = sp.sign_in()
        # 3、断言
        try:
            assert "设备已经参与过活动" in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            sp.return_home()
            # 切换账号
            np = NavigationPage(to_home_page, udid)
            np.switch_navigation('我的')
            mp = MyPage(to_home_page, udid)
            mp.enter_settings_drawer()
            st = SettingsPage(to_home_page, udid)
            st.logout()
            mp.delay(1)
            mp.enter_login_page()
            lg = LoginPage(to_home_page, udid)
            lg.user_login(**eval([row for row in U_data if row.get('title') == '未实名帐号'][0]['request_data']))
            lg.delay(2)
            np.switch_navigation('游戏')
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('签到未实名拦截')
    def test_sign_f2(self, to_home_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入签到页面
        sp = SignPage(to_home_page, udid)
        # 2、点击签到按钮
        text = sp.sign_in()
        # 3、断言
        try:
            assert "完成实名认证" in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            sp.return_home()
            # 退出登录
            np = NavigationPage(to_home_page, udid)
            np.switch_navigation('我的')
            mp = MyPage(to_home_page, udid)
            mp.enter_settings_drawer()
            st = SettingsPage(to_home_page, udid)
            st.logout()
            mp.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

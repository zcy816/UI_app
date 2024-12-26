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
from page_objects.Game_page import GamePage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.login_page import LoginPage


@pytest.mark.sign
@allure.feature('签到功能')
class TestSign(BaseCase):
    name = "签到功能"

    # 签到成功
    @pytest.mark.run(order=25)
    @pytest.mark.success
    @allure.title('签到成功')
    def test_sign_p(self, to_home_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入签到页面
        sp = SignPage(to_home_page)
        # 2、签到成功
        text = sp.sign_s()
        # 3、断言
        try:
            assert '签到成功' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            sp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=26)
    @pytest.mark.fail
    @allure.title('账号已签到')
    def test_sign_f1(self, to_sign_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入签到页面
        sp = SignPage(to_sign_page)
        # 2、再次点击签到按钮
        toast = sp.sign_f()
        # 3、断言
        try:
            assert "账号已经签到过啦" in toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            sp.return_home()
            # 切换账号
            np = NavigationPage(to_sign_page)
            np.switch_navigation('我的')
            mp = MyPage(to_sign_page)
            mp.enter_settings_drawer()
            st = SettingsPage(to_sign_page)
            st.logout()
            mp.delay(1)
            mp.enter_login_page()
            lg = LoginPage(to_sign_page)
            lg.user_login(**settings.TEST_USER2)
            np.switch_navigation('游戏')
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=27)
    @pytest.mark.fail
    @allure.title('设备已签到')
    def test_sign_f2(self, to_sign_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、切换账号进入签到页面
        sp = SignPage(to_sign_page)
        # 2、点击签到按钮
        toast = sp.sign_f2()
        # 3、断言
        try:
            assert "设备已经签到过啦" in toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            sp.return_home()
            # 切换账号
            np = NavigationPage(to_sign_page)
            np.switch_navigation('我的')
            mp = MyPage(to_sign_page)
            mp.enter_settings_drawer()
            st = SettingsPage(to_sign_page)
            st.logout()
            mp.delay(1)
            mp.enter_login_page()
            lg = LoginPage(to_sign_page)
            lg.user_login(**settings.TEST_USER)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

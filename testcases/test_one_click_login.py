# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/10/23 19:26
# Author:Test-hejunrong
# File:test_one_click_login.py
# Software:PyCharm

import pytest
import allure
import settings
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.login_page import LoginPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from common.excel_handler import ExcelHandle

T_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'one_click_login')


@pytest.mark.one
@pytest.mark.skipif(AppBasePage.get_sim_state() != "loaded", reason="设备无手机卡")
@allure.feature('一键登录功能')
class TestOneClickLogin(BaseCase):
    name = '一键登录功能'

    @pytest.mark.run(order=1)
    @pytest.mark.parametrize('case', T_cases)
    @allure.title('一键登录功能')
    def test_one_click_login(self, case, to_login_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、一键登录
        lg = LoginPage(to_login_page)
        lg.one_click_login()
        mp = MyPage(to_login_page)
        # 2、断言
        try:
            assert case['nick_name'] == mp.get_nick_name()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 退出登录
            mp.enter_settings_drawer()
            sp = SettingsPage(to_login_page)
            sp.logout()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

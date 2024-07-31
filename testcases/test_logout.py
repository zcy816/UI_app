# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/14 16:08
# Author:xiaobin
# File:test_logout.py
# Software:PyCharm

import pytest
import allure
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage


@pytest.mark.out
@pytest.mark.skipif(AppBasePage.get_sim_state() != "loaded", reason="设备无手机卡")
@allure.feature('退出登录')
class TestLogout(BaseCase):
    name = '退出登录'

    @pytest.mark.run(order=3)
    @allure.title('退出登录')
    def test_login_out(self, to_logout_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入设置页面
        mp = MyPage(to_logout_page)
        mp.enter_settings_page()
        # 2、退出
        sp = SettingsPage(to_logout_page)
        sp.logout()
        # 3、断言
        try:
            assert mp.get_nick_name() == "未登录"
        except AssertionError as e:
            self.logger.error('退出功能测试失败')
            raise e
        else:
            self.logger.info('退出功能测试成功')
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))


# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_pre_release.py
# @Author: Test-hejunrong
# @Time: 2025/4/9 19:17

import pytest
import allure
from common.base_case import BaseCase
from page_objects.pre_page import PrePage
from page_objects.settings_page import SettingsPage

@pytest.mark.run(order=1)
@pytest.mark.pre
@allure.feature('前置测试')
class TestPre(BaseCase):
    name = "前置测试"

    @allure.title('查看隐私政策和用户协议')
    def test_privacy_policy(self, driver, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、打开APP
        pp = PrePage(driver, udid)
        # 2、查看隐私政策弹窗
        text = pp.get_privacy_policy_content()
        # 3、断言
        try:
            assert '小7手游用户协议' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('进入简化版APP')
    def test_simplified_mode(self, driver, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、打开APP
        pp = PrePage(driver, udid)
        # 2、进入简易模式
        text = pp.enter_simplified_mode()
        # 3、断言
        try:
            assert text == '已进入简易模式'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('切换完整版APP')
    def test_switch_complete_mode(self, driver, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、打开APP
        pp = PrePage(driver, udid)
        # 2、切换完整模式
        text = pp.switch_complete_mode()
        # 3、断言
        try:
            assert text == '切换完整模式成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('连接正式预发')
    def test_link_pre(self, to_settings_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入设置页面
        sp = SettingsPage(to_settings_page, udid)
        # 2、进入后门,连接正式预发
        text = sp.link_pre_release('c4!#ea')
        # 3、断言
        try:
            assert text == '正式预发'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

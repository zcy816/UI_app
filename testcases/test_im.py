# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_im.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:14

import pytest
import allure
import settings
from common.base_case import BaseCase
from page_objects.IM_page import IMPage
from page_objects.navigation_page import NavigationPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.login_page import LoginPage


@pytest.mark.IM
@allure.feature('群聊功能')
class TestIM(BaseCase):
    name = "群聊功能"

    @pytest.mark.run(order=66)
    @allure.title('发送消息')
    def test_send_message(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、发送消息
        im.send_messages('test')
        # 3、断言
        try:
            assert im.verify_message('test') is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=67)
    @allure.title('撤回消息')
    def test_withdraw_message(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、撤回消息
        toast = im.withdraw_messages('test')
        # 3、断言
        try:
            assert toast == '撤回成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=68)
    @pytest.mark.fail
    @allure.title('发送违规消息')
    def test_violation_message(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、发送违规消息
        im.send_messages('共产党')
        # 3、断言
        try:
            assert im.verify_alert_message() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=69)
    @allure.title('删除违规消息')
    def test_delete_message(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、删除消息
        im.delete_message('共产党')
        # 3、断言
        try:
            assert im.verify_alert_message() is False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=70)
    @allure.title('发送通用表情')
    def test_send_emoji(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、发送通用表情
        im.send_messages('[可爱]')
        # 3、断言
        try:
            assert im.verify_message('[可爱]') is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=71)
    @allure.title('撤回表情')
    def test_withdraw_emoji(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、撤回通用表情
        toast = im.withdraw_messages('[可爱]')
        # 3、断言
        try:
            assert toast == '撤回成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=72)
    @allure.title('添加自定义表情')
    def test_add_emoji(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、添加自定义表情
        toast = im.add_emoji()
        # 3、断言
        try:
            assert toast == '成功添加1张图片到我的收藏'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            im.delay(3)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=73)
    @allure.title('删除自定义表情')
    def test_delete_emoji(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、删除自定义表情
        toast = im.delete_emoji()
        # 3、断言
        try:
            assert toast == '成功删除1个表情'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=74)
    @allure.title('发送图片')
    def test_send_picture(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、发送图片
        im.send_picture()
        # 3、断言
        try:
            assert im.verify_picture() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=75)
    @allure.title('撤回图片')
    def test_withdraw_picture(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、撤回图片
        toast = im.withdraw_picture()
        # 3、断言
        try:
            assert toast == '撤回成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            im.restart_app()
            im.delay(3)
            # 切换账号
            np = NavigationPage(to_im_page)
            np.switch_navigation('我的')
            mp = MyPage(to_im_page)
            mp.enter_settings_page()
            sp = SettingsPage(to_im_page)
            sp.logout()
            mp.delay(1)
            mp.enter_login_page()
            lg = LoginPage(to_im_page)
            lg.user_login(**settings.TEST_USER)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

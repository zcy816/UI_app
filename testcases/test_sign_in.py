# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_sign_in.py
# @Author:hejunrong
# @Time : 2023/10/20 19:55

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.sign_in_page import SignInPage
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from page_objects.Game_page import GamePage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.login_page import LoginPage


class TestSignIn(BaseCase):
    name = "签到功能"

    # 签到成功
    @pytest.mark.run(order=21)
    @pytest.mark.success
    @pytest.mark.sign
    def test_signin_s(self,to_signin_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入签到页面
        sip = SignInPage(to_signin_page)
        # 2、点击签到按钮
        sip.delay(1)
        sip.sign_in()
        # 3、查看签到抽奖结果
        text = sip.raffle()
        # 4、断言
        try:
            assert text == '恭喜你获得'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            ab = AppBasePage(to_signin_page)
            ab.restart_app()
            ab.delay(3)
            gp = GamePage(to_signin_page)
            gp.enter_signin_page()
            self.logger.info('================ {} 测试结束================')

    # 今天已签到
    @pytest.mark.run(order=22)
    @pytest.mark.fail
    @pytest.mark.sign
    def test_signin_f1(self,to_signin_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入签到页面
        sip = SignInPage(to_signin_page)
        # 2、再次点击签到按钮
        sip.delay(1)
        sip.sign_in()
        # 3、断言
        try:
            assert '账号已经签到过啦'in sip.get_toast_msg()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            ab = AppBasePage(to_signin_page)
            ab.restart_app()
            ab.delay(3)
            # 切换账号
            np = NavigationPage(to_signin_page)
            np.switch_navigation('我的')
            mp = MyPage(to_signin_page)
            mp.enter_settings_page()
            sp = SettingsPage(to_signin_page)
            sp.logout()
            mp.enter_login_page()
            lp = LoginPage(to_signin_page)
            lp.login(**settings.TEST_USER)
            np.switch_navigation('游戏')
            gp = GamePage(to_signin_page)
            gp.enter_signin_page()
            self.logger.info('================ {} 测试结束================')

    # 设备已签到
    @pytest.mark.run(order=23)
    @pytest.mark.fail
    @pytest.mark.sign
    def test_signin_f2(self,to_signin_page):
        self.logger.info('================ {} 开始测试================')
        # 1、切换账号进入签到页面
        sip = SignInPage(to_signin_page)
        # 2、点击签到按钮
        sip.delay(1)
        sip.sign_in()
        # 3、断言
        try:
            assert '设备已经签到过啦'in sip.get_toast_msg()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            ab = AppBasePage(to_signin_page)
            ab.restart_app()
            ab.delay(3)
            # 切换账号
            np = NavigationPage(to_signin_page)
            np.switch_navigation('我的')
            mp = MyPage(to_signin_page)
            mp.enter_settings_page()
            sp = SettingsPage(to_signin_page)
            sp.logout()
            mp.enter_login_page()
            lp = LoginPage(to_signin_page)
            lp.login(**settings.TEST_USER2)
            self.logger.info('================ {} 测试结束================')

    # # 模拟器不支持签到
    # @pytest.mark.fail
    # @pytest.mark.sign
    # def test_signin_f3(self,to_signin_page):
    #     self.logger.info('================ {} 开始测试================')
    #     # 1、模拟器进入签到页面
    #     sip = SignInPage(to_signin_page)
    #     # 2、点击签到按钮
    #     sip.sign_in()
    #     # 3、断言
    #     try:
    #         assert sip.get_toast_msg() == '暂不支持使用模拟器进行签到哦~'
    #     except AssertionError as e:
    #         self.logger.error('{}测试失败'.format(self.name))
    #         raise e
    #     else:
    #         self.logger.info('{}测试成功'.format(self.name))
    #     finally:
    #         self.logger.info('================ {} 测试结束================')

    # 实名账号已签到（没有条件测试）
    # @pytest.mark.fail
    # @pytest.mark.sign
    # def test_signin_f4(self,to_signin_page):
    #     self.logger.info('================ {} 开始测试================')
    #     # 1、进入签到页面
    #     sip = SignInPage(to_signin_page)
    #     # 2、点击签到按钮（使用模拟器设备）
    #     sip.sign_in()
    #     # 3、断言
    #     try:
    #         assert '抱歉，您的实名账号已经签到过啦' in sip.get_toast_msg()
    #     except AssertionError as e:
    #         self.logger.error('{}测试失败'.format(self.name))
    #         raise e
    #     else:
    #         self.logger.info('{}测试成功'.format(self.name))
    #     finally:
    #         self.logger.info('================ {} 测试结束================')

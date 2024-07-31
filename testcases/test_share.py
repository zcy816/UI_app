# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_share.py
# @Author: Test-hejunrong
# @Time: 2024/6/17 16:40

import pytest
import allure
import settings
from common.base_case import BaseCase
from page_objects.share_page import SharePage
from page_objects.navigation_page import NavigationPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.login_page import LoginPage


@pytest.mark.share
@allure.feature('分享功能')
class TestShare(BaseCase):
    name = "分享功能"

    @pytest.mark.run(order=93)
    @allure.title('邀请有奖分享')
    def test_invite_share(self, to_invite_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入邀请有奖页面
        sp = SharePage(to_invite_page)
        # 2、随机分享
        text = sp.share()
        # 3、断言
        try:
            assert text == 'com.tencent.mm' or text == 'com.tencent.mobileqq'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            sp.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=94)
    @allure.title('小号分享')
    def test_role_share(self, to_role_share_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入小号页面
        sp = SharePage(to_role_share_page)
        # 2、随机分享
        text = sp.share()
        # 3、断言
        try:
            assert text == 'com.tencent.mm' or text == 'com.tencent.mobileqq'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            sp.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=95)
    @allure.title('游戏分享')
    def test_game_share(self, to_game_share_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        sp = SharePage(to_game_share_page)
        # 2、随机分享
        text = sp.share()
        # 3、断言
        try:
            assert text == 'com.tencent.mm' or text == 'com.tencent.mobileqq'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清理第三方分享进程
            sp.clear_share_process()
            sp.delay(1)
            # 重启驱动
            sp.restart_app()
            sp.delay(3)
            # 切换账号
            np = NavigationPage(to_game_share_page)
            np.switch_navigation('我的')
            mp = MyPage(to_game_share_page)
            mp.enter_settings_page()
            sp = SettingsPage(to_game_share_page)
            sp.logout()
            mp.delay(1)
            mp.enter_login_page()
            lg = LoginPage(to_game_share_page)
            lg.user_login(**settings.TEST_USER2)
            mp.enter_month_card_payment()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

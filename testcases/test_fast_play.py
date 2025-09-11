# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_fast_play.py
# @Author: Test-hejunrong
# @Time: 2023/11/9 13:57

import pytest
import allure
from common.base_case import BaseCase
from page_objects.fast_play_page import FastPlayPage
from page_objects.navigation_page import NavigationPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage


@pytest.mark.play
@allure.feature('快玩功能')
class TestFastPlay(BaseCase):
    name = "快玩功能"
    package_name = 'com.fyd.x7sy'

    # 执行需要卸载快玩页面的游戏；鸿蒙系统不支持插件重装，需要安装最新插件
    @pytest.mark.run(order=85)
    @pytest.mark.skip(reason='32位游戏数量不足,暂不测试')
    @allure.title('启动32位快玩游戏')
    def test_install_32bit(self, to_played_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入个人中心
        fp = FastPlayPage(to_played_page)
        # 2、安装32位快玩启动器，并安装32位快玩游戏
        text = fp.install_initiator('auxiliary',300)
        # 3、断言
        try:
            assert text == self.package_name
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除快玩进程
            fp.clear_fastplay_process()
            # 重启APP
            fp.restart_app()
            # 卸载已安装的32位快玩游戏
            fp.uninstall_fastgame()
            # 返回APP首页
            fp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=86)
    @allure.title('启动64位快玩游戏')
    def test_start_game(self, to_played_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入个人中心
        fp = FastPlayPage(to_played_page)
        # 2、启动64位快玩游戏
        text = fp.start_game()
        # 3、断言
        try:
            assert text == self.package_name
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除快玩进程
            fp.clear_fastplay_process()
            # 重启APP
            fp.restart_app()
            # 卸载已安装的64位快玩游戏
            fp.uninstall_fastgame()
            # 清除APP缓存
            fp.restart_app()
            np = NavigationPage(to_played_page)
            np.switch_navigation('我的')
            mp = MyPage(to_played_page)
            mp.enter_settings_page()
            sp = SettingsPage(to_played_page)
            sp.clear_cache()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

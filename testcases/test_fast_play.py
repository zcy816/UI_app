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


@pytest.mark.play
@allure.feature('快玩功能')
@pytest.mark.skip(reason='玩过的游戏列表不可控')
class TestFastPlay(BaseCase):
    name = "快玩功能"

    # 执行需要卸载快玩页面的游戏；鸿蒙系统不支持插件重装，需要安装最新插件
    @pytest.mark.run(order=82)
    @pytest.mark.skip(reason='玩过的游戏列表不可控')
    @allure.title('启动32位快玩游戏')
    def test_install_32bit(self, to_played_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入个人中心
        fp = FastPlayPage(to_played_page)
        # 2、安装32位快玩启动器，并安装32位快玩游戏
        text = fp.install_initiator('auxiliary',300)
        # 3、断言
        try:
            assert text != 'com.smwl.x7market'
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
            # 进入我的页面
            fp.close_popup()
            # 卸载已安装的32位快玩游戏
            fp.uninstall_fastgame()
            # 返回APP首页
            fp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=83)
    @allure.title('启动64位快玩游戏')
    def test_install_64bit(self, to_played_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入个人中心
        fp = FastPlayPage(to_played_page)
        # 2、安装64位快玩启动器，并安装64位快玩游戏
        text = fp.install_initiator('auxiliary64bit')
        # 3、断言
        try:
            assert text != 'com.smwl.x7market'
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
            # 进入我的页面
            fp.close_popup()
            # 卸载已安装的64位快玩游戏
            fp.uninstall_fastgame()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

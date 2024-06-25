# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_fast_play.py
# @Author: Test-hejunrong
# @Time: 2023/11/9 13:57

import pytest
import settings
from common.base_case import BaseCase
from page_objects.fast_play_page import FastPlayPage
from page_objects.navigation_page import NavigationPage
from page_objects.My_page import MyPage
from common.excel_handler import ExcelHandle

S_data64 = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'play_64bit_data')
S_data32 = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'play_32bit_data')
F_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'play_fail_data')


class TestFastPlay(BaseCase):
    name = "快玩功能"

    # 执行需要卸载快玩下载的游戏，安装或更新最新的64位下载器
    @pytest.mark.run(order=45)
    @pytest.mark.fail
    @pytest.mark.play
    @pytest.mark.parametrize('data', F_data)
    def test_start_nonsupport(self, data, to_fast_play_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fast_play_page)
        # 2、搜索快玩游戏
        fp.search_fastgame(**eval(data['request_data']))
        # 3、安装不支持的快玩游戏
        toast = fp.start_nonsupport()
        # 4、断言
        try:
            assert data['error_msg'] == toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=46)
    @pytest.mark.success
    @pytest.mark.play
    @pytest.mark.parametrize('data', S_data32)
    def test_install_32bit(self, data, to_fast_play_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fast_play_page)
        # 2、搜索快玩游戏
        fp.search_fastgame(**eval(data['request_data']))
        # 3、安装32位快玩游戏
        text = fp.install_initiator('auxiliary')
        # 4、断言
        try:
            assert text != 'com.smwl.x7market'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除快玩进程，重启驱动
            fp.clear_fast_play_process()
            fp.delay(3)
            # 回到快玩卡片页
            np = NavigationPage(to_fast_play_page)
            np.switch_navigation('我的')
            mp = MyPage(to_fast_play_page)
            mp.enter_fast_play_page()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=47)
    @pytest.mark.play
    def test_start_32bit(self, to_fast_play_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fast_play_page)
        # 2、卡片页启动32位快玩游戏
        text = fp.start_card()
        # 3、断言
        try:
            assert text != "com.smwl.x7market"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除快玩进程，重启驱动
            fp.clear_fast_play_process()
            fp.delay(3)
            # 回到快玩卡片页
            np = NavigationPage(to_fast_play_page)
            np.switch_navigation('我的')
            mp = MyPage(to_fast_play_page)
            mp.enter_fast_play_page()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=48)
    @pytest.mark.play
    def test_uninstall_32bit(self, to_fast_play_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fast_play_page)
        # 2、卸载已安装的32位快玩游戏
        text = fp.uninstall_fastgame()
        # 3、断言
        try:
            assert text == '双开功能'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=49)
    @pytest.mark.success
    @pytest.mark.play
    @pytest.mark.parametrize('data', S_data64)
    def test_install_64bit(self, data, to_fast_play_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fast_play_page)
        # 2、搜索快玩游戏
        fp.search_fastgame(**eval(data['request_data']))
        # 3、安装64位快玩游戏
        text = fp.install_initiator('auxiliary64bit')
        # 4、断言
        try:
            assert text != 'com.smwl.x7market'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除快玩进程，重启驱动
            fp.clear_fast_play_process()
            fp.delay(3)
            # 回到快玩卡片页
            np = NavigationPage(to_fast_play_page)
            np.switch_navigation('我的')
            mp = MyPage(to_fast_play_page)
            mp.enter_fast_play_page()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=50)
    @pytest.mark.play
    def test_start_64bit(self, to_fast_play_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fast_play_page)
        # 2、卡片页启动64位快玩游戏
        text = fp.start_card()
        # 3、断言
        try:
            assert text != "com.smwl.x7market"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除快玩进程，重启驱动
            fp.clear_fast_play_process()
            fp.delay(3)
            # 回到快玩卡片页
            np = NavigationPage(to_fast_play_page)
            np.switch_navigation('我的')
            mp = MyPage(to_fast_play_page)
            mp.enter_fast_play_page()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=51)
    @pytest.mark.play
    def test_uninstall_64bit(self, to_fast_play_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fast_play_page)
        # 2、卸载已安装的64位快玩游戏
        text = fp.uninstall_fastgame()
        # 3、断言
        try:
            assert text == '双开功能'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

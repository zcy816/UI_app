# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_fastplay.py
# @Author: Test-hejunrong
# @Time: 2023/11/9 13:57

import pytest
import settings
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.fastplay_page import FastPlayPage
from page_objects.navigation_page import NavigationPage
from page_objects.My_page import MyPage
from common.excel_handler import ExcelHandle

S_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'fastplay_success_data')
F_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'fastplay_fail_data')


class TestFastPlay(BaseCase):
    name = "快玩功能"

    # 执行需要卸载快玩下载的游戏，安装或更新最新的64位下载器
    @pytest.mark.run(order=60)
    @pytest.mark.fail
    @pytest.mark.play
    @pytest.mark.parametrize('data', F_data)
    def test_start_unsupport(self, data, to_fastplay_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fastplay_page)
        # 2、搜索快玩游戏
        fp.search_fastgame(**eval(data['request_data']))
        # 3、安装不支持的快玩游戏
        toast = fp.start_unsupport()
        # 4、断言
        try:
            assert data['error_msg'] == toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=61)
    @pytest.mark.success
    @pytest.mark.play
    @pytest.mark.parametrize('data', S_data)
    def test_install_fastgame(self, data, to_fastplay_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fastplay_page)
        # 2、搜索快玩游戏
        fp.search_fastgame(**eval(data['request_data']))
        # 3、安装64位快玩游戏
        toast = fp.install_fastgame()
        # 4、断言
        try:
            assert data['error_msg'] == toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=62)
    @pytest.mark.play
    @pytest.mark.parametrize('data', S_data)
    def test_start_popup(self, data, to_fastplay_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fastplay_page)
        # 2、弹窗启动64位快玩游戏
        text = fp.start_popup()
        # 3、断言
        try:
            assert data['title'] == text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除快玩进程，重启驱动
            ab = AppBasePage(to_fastplay_page)
            ab.clear_fastplay()
            ab.delay(3)
            # 回到快玩卡片页
            np = NavigationPage(to_fastplay_page)
            np.switch_navigation('我的')
            mp = MyPage(to_fastplay_page)
            mp.enter_fastpaly_page()
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=63)
    @pytest.mark.play
    def test_start_card(self, to_fastplay_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fastplay_page)
        # 2、卡片页启动64位快玩游戏
        text = fp.start_card()
        # 3、断言
        try:
            assert text == "是否确认将游戏添加至桌面？"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除快玩进程，重启驱动
            ab = AppBasePage(to_fastplay_page)
            ab.clear_fastplay()
            ab.delay(3)
            # 回到快玩卡片页
            np = NavigationPage(to_fastplay_page)
            np.switch_navigation('我的')
            mp = MyPage(to_fastplay_page)
            mp.enter_fastpaly_page()
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=64)
    @pytest.mark.play
    def test_uninstall_fastgame(self, to_fastplay_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入快玩卡片页
        fp = FastPlayPage(to_fastplay_page)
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
            self.logger.info('================ {} 测试结束================')

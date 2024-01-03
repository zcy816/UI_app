# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_fastplay.py
# @Author:hejunrong
# @Time : 2023/11/9 13:57

import allure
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

    # 模拟器不支持快玩
    # @pytest.mark.fail
    # @pytest.mark.double
    # def test_simulator_fastgame(self,to_fastplay_page):
    #     self.logger.info('================ {} 开始测试================')
    #     # 1、进入快玩卡片页
    #     fp = FastPlayPage(to_fastplay_page)
    #     # 2、选择游戏
    #     fp.simulator_fastgame()
    #     # 3、断言
    #     try:
    #         assert fp.get_toast_msg() == '该设备暂不适配双开功能'
    #     except AssertionError as e:
    #         self.logger.error('{}测试失败'.format(self.name))
    #         raise e
    #     else:
    #         self.logger.info('{}测试成功'.format(self.name))
    #     finally:
    #         self.logger.info('================ {} 测试结束================')

    # @pytest.mark.run(order=59)
    # @pytest.mark.fail
    # @pytest.mark.double
    # @pytest.mark.parametrize('data',F_data)
    # def test_firing_unsupport(self,data,to_fastplay_page):
    #     self.logger.info('================ {} 开始测试================')
    #     # 1、进入快玩卡片页
    #     fp = FastPlayPage(to_fastplay_page)
    #     # 2、搜索快玩游戏
    #     fp.search_fastgame(**eval(data['request_data']))
    #     # 3、启动未安装的不支持快玩的游戏
    #     fp.firing_unsupport()
    #     # 4、断言
    #     try:
    #         assert fp.get_toast_msg() == '该游戏暂不支持双开'
    #     except AssertionError as e:
    #         self.logger.error('{}测试失败'.format(self.name))
    #         raise e
    #     else:
    #         self.logger.info('{}测试成功'.format(self.name))
    #     finally:
    #         self.logger.info('================ {} 测试结束================')
    #
    # @pytest.mark.run(order=60)
    # @pytest.mark.success
    # @pytest.mark.double
    # @pytest.mark.parametrize('data',S_data)
    # def test_firing_uninstall(self,data,to_fastplay_page):
    #     self.logger.info('================ {} 开始测试================')
    #     # 1、进入快玩卡片页
    #     fp = FastPlayPage(to_fastplay_page)
    #     # 2、搜索快玩游戏
    #     fp.search_fastgame(**eval(data['request_data']))
    #     # 3、启动未安装的支持快玩的游戏
    #     text = fp.firing_uninstall()
    #     # 4、断言
    #     try:
    #         assert text == '后台加载'
    #     except AssertionError as e:
    #         self.logger.error('{}测试失败'.format(self.name))
    #         raise e
    #     else:
    #         self.logger.info('{}测试成功'.format(self.name))
    #     finally:
    #         # 重启驱动
    #         ab = AppBasePage(to_fastplay_page)
    #         ab.delay(3)
    #         ab.restart_app()
    #         # 回到快玩卡片页
    #         np = NavigationPage(to_fastplay_page)
    #         np.switch_navigation('我的')
    #         mp = MyPage(to_fastplay_page)
    #         mp.click_double_open()
    #         self.logger.info('================ {} 测试结束================')
    #
    # @pytest.mark.run(order=61)
    # @pytest.mark.double
    # def test_firing_install(self,to_fastplay_page):
    #     self.logger.info('================ {} 开始测试================')
    #     # 1、进入快玩卡片页
    #     fp = FastPlayPage(to_fastplay_page)
    #     # 2、启动已安装的快玩游戏
    #     text = fp.firing_install()
    #     # 3、断言
    #     try:
    #         assert text == '后台加载'
    #     except AssertionError as e:
    #         self.logger.error('{}测试失败'.format(self.name))
    #         raise e
    #     else:
    #         self.logger.info('{}测试成功'.format(self.name))
    #     finally:
    #         # 重启驱动
    #         ab = AppBasePage(to_fastplay_page)
    #         ab.restart_app()
    #         ab.delay(3)
    #         # 回到快玩卡片页
    #         np = NavigationPage(to_fastplay_page)
    #         np.switch_navigation('我的')
    #         mp = MyPage(to_fastplay_page)
    #         mp.click_double_open()
    #         self.logger.info('================ {} 测试结束================')
    #
    # @pytest.mark.run(order=62)
    # @pytest.mark.double
    # def test_uninstall_fastgame(self,to_fastplay_page):
    #     self.logger.info('================ {} 开始测试================')
    #     # 1、进入快玩卡片页
    #     fp = FastPlayPage(to_fastplay_page)
    #     # 2、卸载已安装的快玩游戏
    #     text = fp.uninstall_fastgame()
    #     # 3、断言
    #     try:
    #         assert text == '双开功能'
    #     except AssertionError as e:
    #         self.logger.error('{}测试失败'.format(self.name))
    #         raise e
    #     else:
    #         self.logger.info('{}测试成功'.format(self.name))
    #     finally:
    #         self.logger.info('================ {} 测试结束================')



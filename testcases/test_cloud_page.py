# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_cloud_page.py
# @Author: Test-hejunrong
# @Time: 2023/11/9 19:42

import pytest
import allure
import settings
from common.base_case import BaseCase
from page_objects.cloud_page import CloudPage
from common.excel_handler import ExcelHandle

C_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'cloud_onhook_data')


@pytest.mark.cloud
@allure.feature('云玩功能')
class TestCloudPage(BaseCase):
    name = "云玩功能"

    # 执行需要后台发放1台云挂机设备
    @pytest.mark.run(order=40)
    @allure.title('进入云试玩')
    def test_enter_cloud_game(self, to_game_details_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        cp = CloudPage(to_game_details_page)
        # 2、点击云试玩
        text = cp.enter_cloud_game()
        # 3、断言
        try:
            assert text == '退出'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=41)
    @allure.title('退出云试玩')
    def test_exit_cloud_game(self, to_game_details_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        cp = CloudPage(to_game_details_page)
        # 2、退出云试玩
        text = cp.exit_cloud_game()
        # 3、断言
        try:
            assert text == '云试玩'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            cp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=42)
    @pytest.mark.success
    @pytest.mark.parametrize('data', C_data)
    @allure.title('进入云挂机')
    def test_firing_support(self, data, to_cloud_onhook_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入云挂机卡片页
        cp = CloudPage(to_cloud_onhook_page)
        # 2、搜索云挂机游戏
        cp.search_cloud_onhook(**eval(data['request_data']))
        # 3、启动云挂机
        text = cp.firing_support()
        # 4、断言
        try:
            assert text == '确定'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=43)
    @allure.title('返回云挂机')
    def test_firing_onhook(self, to_cloud_onhook_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入云挂机卡片页
        cp = CloudPage(to_cloud_onhook_page)
        # 3、返回云挂机卡片
        text = cp.back_to_cloud_onhook()
        # 4、断言
        try:
            assert text == '挂机中'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=44)
    @allure.title('退出云挂机')
    def test_exit_onhook(self, to_cloud_onhook_page):
        self.logger.info('================<{}>开始测试================'.format(self.name))
        # 1、进入云挂机卡片页
        cp = CloudPage(to_cloud_onhook_page)
        # 2、退出云挂机中的游戏
        cp.exit_cloud_onhook()
        # 3、断言
        try:
            assert cp.get_toast_msg() == '已成功退出挂机'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP首页
            cp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

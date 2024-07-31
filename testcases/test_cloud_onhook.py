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
from page_objects.cloud_onhook_page import CloudOnHookPage
from common.excel_handler import ExcelHandle

S_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'cloud_onhook_success_data')
F_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'cloud_onhook_fail_data')


@pytest.mark.cloud
@allure.feature('云挂机功能')
class TestCloudOnHookPage(BaseCase):
    name = "云挂机功能"

    # 执行需要后台发放1台云挂机设备
    @pytest.mark.run(order=41)
    @pytest.mark.fail
    @pytest.mark.parametrize('data', F_data)
    @allure.title('启动不支持云挂机的游戏')
    def test_firing_nonsupport(self, data, to_cloud_onhook_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入云挂机卡片页
        cp = CloudOnHookPage(to_cloud_onhook_page)
        # 2、搜索云挂机游戏
        cp.search_cloud_onhook(**eval(data['request_data']))
        # 3、闲置中启动不支持云挂机的游戏
        cp.firing_nonsupport()
        # 4、断言
        try:
            assert cp.get_toast_msg() == '当前游戏暂时不支持云挂机'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=42)
    @pytest.mark.success
    @pytest.mark.parametrize('data', S_data)
    @allure.title('启动未挂机的游戏')
    def test_firing_support(self, data, to_cloud_onhook_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入云挂机卡片页
        cp = CloudOnHookPage(to_cloud_onhook_page)
        # 2、搜索云挂机游戏
        cp.search_cloud_onhook(**eval(data['request_data']))
        # 3、启动未挂机的游戏
        cp.firing_support()
        # 4、返回云挂机卡片
        text = cp.back_to_cloud_onhook()
        # 5、断言
        try:
            assert text == '挂机中'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=43)
    @allure.title('启动挂机中的游戏')
    def test_firing_onhook(self, to_cloud_onhook_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入云挂机卡片页
        cp = CloudOnHookPage(to_cloud_onhook_page)
        # 2、挂机中启动云挂机游戏
        cp.firing_onhook()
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
    @allure.title('退出云挂机中的游戏')
    def test_exit_onhook(self, to_cloud_onhook_page):
        self.logger.info('================<{}>开始测试================'.format(self.name))
        # 1、进入云挂机卡片页
        cp = CloudOnHookPage(to_cloud_onhook_page)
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
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

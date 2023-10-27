# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_download.py
# @Author:hejunrong
# @Time : 2023/10/18 9:28

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.download_page import DownloadPage
from common.excel_handler import ExcelHandle

# S_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'download_success_cases')


class TestDownload(BaseCase):
    name = "游戏下载"


    def test_home_search(self,to_search_page):
        self.logger.info('================ {} 开始测试================')
        # 1、搜索'爱琳诗篇'
        dp = DownloadPage(to_search_page)
        # 2、查看搜索结果
        text1,text2 = dp.home_search()
        # 3、断言
        try:
            assert text1 == '爱琳诗篇-新征程'
            assert text2 == '礼包'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.down
    def test_details_download(self,to_search_page):
        self.logger.info('================ {} 开始测试================')
        # 1、搜索'爱琳诗篇'
        dp = DownloadPage(to_search_page)
        # 2、进入游戏详情页
        dp.home_search()
        # 3、下载游戏
        dp.details_download_wifi()
        # 4、断言
        try:
            assert dp.get_toast_msg() == '已添加到下载管理中'
            # assert case['error_msg'] in toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_firstlaunch_download(self, to_firstlaunch_page):
        self.logger.info('================ {} 开始测试================')
        # 1、点击‘今日首发’游戏
        dp = DownloadPage(to_firstlaunch_page)
        # 2、进入游戏详情页
        dp.details_download_wifi()
        # 3、下载游戏
        toast = dp.details_download_wifi()
        # 4、断言
        try:
            assert toast == '已添加到下载管理中'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_center_download(self,to_reservation_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入个人中心页面-我预约的
        dp = DownloadPage(to_reservation_page)
        # 2、点击下载
        toast = dp.center_download_wifi()
        # 3、断言
        try:
            assert toast == '已添加到下载管理中'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_roles_search(self,to_emption_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入回收购买页面
        dp = DownloadPage(to_emption_page)
        # 2、查看搜索结果
        test1,test2 = dp.emption_search()
        # 3、断言
        try:
            assert test1 == '爱琳诗篇-新征程'
            assert test2 == '成交记录'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_roles_download(self,to_emption_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入回收购买页面
        dp = DownloadPage(to_emption_page)
        # 2、进入角色信息列表
        dp.emption_search()
        # 3、点击售价80的角色详情页
        dp.screen80()
        # 4、点击下载
        toast = dp.roles_download_wifi()
        # 5、断言
        try:
            assert toast == '已添加到下载管理中'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_download_result(self,to_download_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入下载管理
        dp = DownloadPage(to_download_page)
        # 2、查看下载结果
        text = dp.download_result()
        # 3、断言
        try:
            assert text != '打开'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_cancer_download(self,to_download_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入下载管理
        dp = DownloadPage(to_download_page)
        # 2、取消游戏下载
        text = dp.cancer_download()
        # 3、断言
        try:
            assert text == '取消下载'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

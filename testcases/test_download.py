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
from page_objects.details_page import DetailsPage
from page_objects.trade_page import TradePage
from page_objects.My_page import MyPage
from page_objects.Game_page import GamePage
from page_objects.Recovery_page import RecoveryPage

class TestDownload(BaseCase):
    name = "游戏下载"

    @pytest.mark.download
    def test_details_download(self,to_gamedetails_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入游戏详情页
        dp = DetailsPage(to_gamedetails_page)
        # 2、下载游戏
        dp.details_download()
        # 3、断言
        try:
            assert dp.get_toast_msg() == '已添加到下载管理中'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_firstlaunch_download(self, to_firstlaunch_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入"今日首发"游戏详情页
        dp = DetailsPage(to_firstlaunch_page)
        # 2、下载游戏
        dp.details_download()
        # 3、断言
        try:
            assert dp.get_toast_msg() == '已添加到下载管理中'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    def test_role_download(self,to_roledetails_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入角色详情页
        tp = TradePage(to_roledetails_page)
        # 2、点击下载
        tp.role_download()
        # 3、断言
        try:
            assert tp.get_toast_msg() == '已添加到下载管理中'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    def test_center_download(self,to_reservation_page):
        self.logger.info('================ {} 开始测试================')
        # 1、个人中心-我预约的
        mp = MyPage(to_reservation_page)
        # 2、点击下载
        mp.center_download()
        # 3、断言
        try:
            assert mp.get_toast_msg() == '已添加到下载管理中'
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
        mp = MyPage(to_download_page)
        # 2、查看下载结果
        text = mp.download_result()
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
        mp = MyPage(to_download_page)
        # 2、取消游戏下载
        text = mp.cancer_download()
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

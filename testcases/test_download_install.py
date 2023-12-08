# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_download_install.py
# @Author:hejunrong
# @Time : 2023/10/18 9:28

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.download_install import DownloadInstall

class TestDownloadInstall(BaseCase):
    name = "下载安装"


    @pytest.mark.download_install
    def test_details_download(self,to_game_details_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入游戏详情页
        di = DownloadInstall(to_game_details_page)
        # 2、下载游戏
        toast = di.details_download()
        # 3、安装
        text = di.game_install()
        # 4、断言
        try:
            assert toast == '已添加到下载管理中'
            assert text == '安装成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.download_install
    def test_firstlaunch_download(self, to_first_launch_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入"今日首发"游戏详情页
        dp = DownloadInstall(to_first_launch_page)
        # 2、下载游戏
        toast = dp.details_download()
        # 3、安装
        text = dp.game_install()
        # 4、断言
        try:
            assert toast == '已添加到下载管理中'
            assert text == '安装成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.download_install
    def test_role_download(self,to_role_details_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入角色详情页
        di = DownloadInstall(to_role_details_page)
        # 2、点击下载
        toast = di.role_download()
        # 3、安装
        text = di.game_install()
        # 4、断言
        try:
            assert toast == '已添加到下载管理中'
            assert text == '安装成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.download_install
    def test_center_download(self,to_reservation_page):
        self.logger.info('================ {} 开始测试================')
        # 1、个人中心-我预约的
        di = DownloadInstall(to_reservation_page)
        # 2、点击下载
        toast = di.center_download()
        # 3、安装
        text = di.game_install()
        # 4、断言
        try:
            assert toast == '已添加到下载管理中'
            assert text == '安装成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.downlown_result
    def test_download_result(self,to_download_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入下载管理
        di = DownloadInstall(to_download_page)
        # 2、查看下载结果
        text = di.download_result()
        # 3、断言
        try:
            assert text == '打开'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.cancer_download
    def test_cancer_download(self,to_download_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入下载管理
        di = DownloadInstall(to_download_page)
        # 2、取消游戏下载
        text = di.cancer_download()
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

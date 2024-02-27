# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_download_install.py
# @Author:hejunrong
# @Time : 2023/10/18 9:28

import pytest
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.download_install import DownloadInstall


class TestDownloadInstall(BaseCase):
    name = "下载安装"

    # 执行需要授权手机：小7APP安装未知应用权限
    @pytest.mark.run(order=72)
    @pytest.mark.down
    def test_role_download(self, to_role_details_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入角色详情页
        di = DownloadInstall(to_role_details_page)
        # 2、点击下载
        di.role_download()
        di.delay(10)
        # 3、安装
        di.game_install_redmi()
        di.delay(3)
        # 4、查看安装结果
        text = di.install_result_redmi()
        # 5、断言
        try:
            assert text == '完成'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            ab = AppBasePage(to_role_details_page)
            ab.restart_app()
            ab.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=73)
    @pytest.mark.down
    def test_details_download(self, to_game_details_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入游戏详情页
        di = DownloadInstall(to_game_details_page)
        # 2、下载游戏
        toast = di.details_download()
        di.delay(10)
        # 3、安装
        di.game_install_redmi()
        di.delay(3)
        # 4、查看安装结果
        text = di.install_result_redmi()
        # 5、断言
        try:
            assert toast == '已添加到下载管理中' and text == '完成'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            ab = AppBasePage(to_game_details_page)
            ab.restart_app()
            ab.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=74)
    @pytest.mark.down
    def test_cloud_download(self, to_cloudgame_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入云试玩内
        di = DownloadInstall(to_cloudgame_page)
        # 2、下载游戏
        toast = di.cloud_download()
        di.delay(10)
        # 3、安装
        di.game_install_redmi()
        di.delay(3)
        # 4、查看安装结果
        text = di.install_result_redmi()
        # 5、断言
        try:
            assert toast == '已添加到下载管理中' and text == '完成'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            ab = AppBasePage(to_cloudgame_page)
            ab.restart_app()
            ab.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=75)
    @pytest.mark.down
    def test_center_download(self, to_played_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入我玩过的
        di = DownloadInstall(to_played_page)
        # 2、点击下载
        toast = di.center_download()
        di.delay(10)
        # 3、安装
        di.game_install_redmi()
        di.delay(5)
        # 4、查看安装结果
        text = di.install_result_redmi()
        # 5、断言
        try:
            assert toast == '已添加到下载管理中' and text == '完成'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            ab = AppBasePage(to_played_page)
            ab.restart_app()
            ab.delay(3)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=76)
    @pytest.mark.down
    def test_download_result(self,to_download_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入下载管理
        di = DownloadInstall(to_download_page)
        # 2、查看下载结果
        di.delay(2)
        text1,text2,text3,text4 = di.download_result()
        # 3、断言
        try:
            assert text1 == text2 == text3 == text4 == '打开'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

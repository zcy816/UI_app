# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_download_install.py
# @Author: Test-hejunrong
# @Time: 2023/10/18 9:28

import pytest
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.download_install import DownloadInstall


class TestDownloadInstall(BaseCase):
    name = "下载安装"

    # 小米设备执行需要关掉 MIUI优化，鸿蒙设备暂不支持
    @pytest.mark.run(order=1)
    @pytest.mark.down
    @pytest.mark.skipif(AppBasePage.get_phone_brand() == "huawei", reason='不支持鸿蒙系统')
    def test_details_download(self, to_game_details_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        di = DownloadInstall(to_game_details_page)
        # 2、下载游戏
        di.details_download()
        # 3、安装
        text = di.app_install(300)
        # 4、断言
        try:
            assert '完成' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 1、返回手机桌面
            di.return_desktop()
            di.delay(1)
            # 2、卸载游戏
            di.uninstall_game('com.cwlr.x7sy')
            di.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=35)
    @pytest.mark.down
    @pytest.mark.skipif(AppBasePage.get_phone_brand() == "huawei", reason='不支持鸿蒙系统')
    def test_center_download(self, to_played_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我玩过的
        di = DownloadInstall(to_played_page)
        # 2、点击下载
        di.center_download()
        # 3、安装
        text = di.app_install(300)
        # 4、断言
        try:
            assert '完成' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 1、返回手机桌面
            di.return_desktop()
            di.delay(1)
            # 2、卸载游戏
            di.uninstall_game('com.moling.x7sy')
            di.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=57)
    @pytest.mark.down
    @pytest.mark.skipif(AppBasePage.get_phone_brand() == "huawei", reason='不支持鸿蒙系统')
    def test_cloud_download(self, to_cloud_game_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入云试玩内
        di = DownloadInstall(to_cloud_game_page)
        # 2、下载游戏
        di.cloud_download()
        # 3、安装
        text = di.app_install(300)
        # 4、断言
        try:
            assert '完成' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 1、返回手机桌面
            di.return_desktop()
            di.delay(1)
            # 2、卸载游戏
            di.uninstall_game('com.st.qsjjc.x7sy')
            di.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=92)
    @pytest.mark.down
    @pytest.mark.skipif(AppBasePage.get_phone_brand() == "huawei", reason='不支持鸿蒙系统')
    def test_role_download(self, to_role_details_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入角色详情页
        di = DownloadInstall(to_role_details_page)
        # 2、点击下载
        di.role_download()
        # 3、安装
        text = di.app_install(300)
        # 4、断言
        try:
            assert '完成' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 1、返回手机桌面
            di.return_desktop()
            di.delay(1)
            # 2、卸载游戏
            di.uninstall_game('com.lhtlym.x7sy')
            di.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

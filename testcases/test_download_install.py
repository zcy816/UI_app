# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_download_install.py
# @Author: Test-hejunrong
# @Time: 2023/10/18 9:28

import pytest
import allure
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.download_install import DownloadInstall
from page_objects.navigation_page import NavigationPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage


@pytest.mark.down
@pytest.mark.skipif(AppBasePage.get_phone_brand() == "huawei", reason='不支持鸿蒙系统')
@allure.feature('下载安装')
class TestDownloadInstall(BaseCase):
    name = "下载安装"
    package_name = 'com.fyd.x7sy'

    # 小米设备执行需要关掉 MIUI优化，鸿蒙设备暂不支持
    @pytest.mark.run(order=84)
    @allure.title('游戏详情页下载')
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
            di.uninstall_game(self.package_name)
            di.delay(1)
            # 3、重启APP
            di.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=85)
    @pytest.mark.skip(reason='玩过的游戏列表不可控')
    @allure.title('我玩过的下载')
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
            di.uninstall_game(self.package_name)
            di.delay(1)
            # 3、重启APP
            di.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=86)
    @allure.title('云试玩下载')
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
            di.uninstall_game(self.package_name)
            di.delay(1)
            # 3、清除APP缓存
            di.restart_app()
            np = NavigationPage(to_cloud_game_page)
            np.switch_navigation('我的')
            mp = MyPage(to_cloud_game_page)
            mp.enter_settings_page()
            sp = SettingsPage(to_cloud_game_page)
            sp.clear_cache()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

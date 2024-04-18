# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_uninstall_game.py
# @Author:hejunrong
# @Time : 2024/3/8 14:52

import pytest
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.download_install import DownloadInstall


class TestUninstallGame(BaseCase):
    name = "卸载游戏"

    @pytest.mark.run(order=68)
    @pytest.mark.down
    def test_uninstall_game(self,to_download_page):
        self.logger.info('================ {} 开始测试================')
        # 1、返回手机桌面
        ab = AppBasePage(to_download_page)
        ab.return_desktop()
        ab.delay(1)
        # 2、卸载游戏
        di = DownloadInstall(to_download_page)
        di.uninstall_game_redmi(540,1700)
        di.delay(1)
        # 3、断言
        try:
            assert di.check_uninstall() == True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')
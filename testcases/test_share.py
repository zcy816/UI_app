# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_share.py
# @Author: Test-hejunrong
# @Time: 2024/6/17 16:40

import pytest
import allure
from common.base_case import BaseCase
from page_objects.share_page import SharePage
from page_objects.live_page import LivePage


@pytest.mark.share
@allure.feature('分享功能')
class TestShare(BaseCase):
    name = "分享功能"

    @pytest.mark.run(order=50)
    @pytest.mark.skip(reason='交易重构')
    @allure.title('小号分享')
    def test_role_share(self, to_role_share_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入小号页面
        sp = SharePage(to_role_share_page)
        # 2、随机分享
        text = sp.channel_share()
        # 3、断言
        try:
            assert text == 'com.tencent.mm' or text == 'com.tencent.mobileqq'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            sp.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=51)
    @allure.title('游戏分享')
    def test_game_share(self, to_game_share_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入游戏详情页
        sp = SharePage(to_game_share_page)
        # 2、随机分享
        text = sp.channel_share()
        # 3、断言
        try:
            assert text == 'com.tencent.mm' or text == 'com.tencent.mobileqq'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启驱动
            sp.restart_app()
            sp.delay(3)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=52)
    @allure.title('直播分享')
    def test_live_share(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入直播内页
        lp = LivePage(to_live_page)
        # 2、随机分享
        text = lp.live_share()
        # 3、断言
        try:
            assert text == 'com.tencent.mm' or text == 'com.tencent.mobileqq'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清理第三方分享进程
            lp.clear_share_process()
            lp.delay(1)
            # 重启驱动
            lp.restart_app()
            lp.delay(3)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

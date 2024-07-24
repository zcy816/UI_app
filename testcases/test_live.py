# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_live.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:14

import pytest
from common.base_case import BaseCase
from page_objects.live_page import LivePage


class TestLive(BaseCase):
    name = "弹幕游戏页面"

    @pytest.mark.run(order=58)
    @pytest.mark.live
    def test_live_search(self, to_live_column):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入弹幕游戏分栏
        lp = LivePage(to_live_column)
        # 2、违规发言
        text = lp.search_live()
        # 3、断言
        try:
            assert text == "说点什么吧～"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 关闭礼物特效
            lp.close_gift_effect()
            # 收起列表
            lp.return_once()
            lp.delay(1)
            # 重启驱动
            lp.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=59)
    @pytest.mark.live
    def test_live_speak(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入弹幕游戏
        lp = LivePage(to_live_page)
        # 2、违规发言
        lp.live_speak("共产党")
        # 3、断言
        try:
            assert lp.alert_message() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=60)
    @pytest.mark.success
    @pytest.mark.live
    def test_live_gift(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入弹幕游戏
        lp = LivePage(to_live_page)
        # 2、直播送礼
        toast = lp.live_gift('123123')
        # 3、断言
        try:
            assert '赠送成功' in toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            lp.return_once()
            lp.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=61)
    @pytest.mark.live
    def test_join_group(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入弹幕游戏
        lp = LivePage(to_live_page)
        # 2、加入群聊
        text = lp.join_group()
        # 3、断言
        try:
            assert text == "和大家说点什么吧"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=62)
    @pytest.mark.live
    def test_group_live(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入弹幕游戏
        lp = LivePage(to_live_page)
        # 2、群聊进入直播
        text = lp.enter_live()
        # 3、断言
        try:
            assert text == "说点什么吧～"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=63)
    @pytest.mark.live
    def test_exit_group(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入弹幕游戏
        lp = LivePage(to_live_page)
        # 2、退出群聊
        text = lp.exit_group()
        # 3、断言
        try:
            assert text == "说点什么吧～"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=64)
    @pytest.mark.live
    def test_live_rule(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入弹幕游戏
        lp = LivePage(to_live_page)
        # 2、查看直播规则
        text = lp.live_rule()
        # 3、断言
        try:
            assert text == '玩法规则'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            lp.return_once()
            lp.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=65)
    @pytest.mark.success
    @pytest.mark.live
    def test_live_audience(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入弹幕游戏
        lp = LivePage(to_live_page)
        # 2、查看直播观众列表
        text = lp.live_audience()
        # 3、断言
        try:
            assert text == "活跃排行"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

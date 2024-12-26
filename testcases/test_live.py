# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_live.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:14

import pytest
import allure
from common.base_case import BaseCase
from page_objects.live_page import LivePage


@pytest.mark.live
@allure.feature('直播页面')
class TestLive(BaseCase):
    name = "直播页面"

    @pytest.mark.run(order=53)
    @allure.title('搜索直播')
    def test_live_search(self, to_live_list):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入直播分栏
        lp = LivePage(to_live_list)
        # 2、搜索直播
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
            # 返回APP首页
            lp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=54)
    @pytest.mark.fail
    @allure.title('违规发言')
    def test_live_speak(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入直播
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

    @pytest.mark.run(order=55)
    @allure.title('直播送礼')
    def test_live_gift(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入直播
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

    @pytest.mark.run(order=56)
    @allure.title('加入群聊')
    def test_join_group(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入直播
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

    @pytest.mark.run(order=57)
    @allure.title('跳转直播')
    def test_group_live(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入直播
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

    @pytest.mark.run(order=58)
    @allure.title('退出群聊')
    def test_exit_group(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入直播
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

    @pytest.mark.run(order=59)
    @allure.title('查看直播规则')
    def test_live_rule(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入直播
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

    @pytest.mark.run(order=60)
    @allure.title('查看直播观众列表')
    def test_live_audience(self, to_live_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入直播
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
            # 返回APP首页
            lp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

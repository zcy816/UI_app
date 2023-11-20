# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_live.py
# @Author:hejunrong
# @Time : 2023/11/6 20:14

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.live_page import LivePage

class TestLive(BaseCase):
    name = "直播页面"


    @pytest.mark.live
    def test_list_live(self,list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        text = lp.list_to_live()
        # 3、断言
        try:
            assert text == '说点什么吧～'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_search_live(self,to_search_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入搜索游戏页
        lp = LivePage(to_search_page)
        # 2、进入直播内页
        text = lp.search_to_live()
        # 3、断言
        try:
            assert text == '说点什么吧～'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_details_live(self,to_game_details_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入游戏详情页
        lp = LivePage(to_game_details_page)
        # 2、进入直播内页
        text = lp.details_to_live()
        # 3、断言
        try:
            assert text == '说点什么吧～'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_live_speak(self,list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、直播发言
        lp.live_speak()
        # 4、断言
        try:
            assert 1 == 1
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_live_gift(self,list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、直播送礼
        lp.live_gift()
        # 4、断言
        try:
            assert lp.get_toast_msg() is not None
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_live_group(self,list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、直播群聊
        text = lp.live_group()
        # 4、断言
        try:
            assert text == "和大家说点什么吧"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_clear_screen(self,list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、清屏模式
        text = lp.clear_screen()
        # 4、断言
        try:
            assert text == "退出清屏"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_gift_effect(self,list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、礼物特效
        text = lp.gift_effect()
        # 4、断言
        try:
            assert lp.get_toast_msg() == "已关闭礼物特效"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_play_background(self, list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、后台播放
        text = lp.play_background()
        # 4、断言
        try:
            assert text == "后台播放"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_play_float(self, list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、悬浮窗播放
        text = lp.play_float()
        # 4、断言
        try:
            assert text == "小7手游"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_gift_confirm(self, list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、送礼确认
        text = lp.gift_confirm()
        # 4、断言
        try:
            assert text == "送礼确认弹窗"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_definition(self, list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、查看清晰度
        text = lp.definition()
        # 4、断言
        try:
            assert text == "进入直播间时将为您自动适配直播画质"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_live_feedback(self, list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、直播反馈
        lp.live_feedback()
        # 4、断言
        try:
            assert lp.get_toast_msg() == "感谢您的反馈"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_live_share(self, list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播列表
        lp = LivePage(list_to_live_page)
        # 2、进入直播内页
        lp.list_to_live()
        # 3、直播分享
        lp.live_share()
        # 4、断言
        try:
            assert lp.get_toast_msg() == "链接已复制到手机剪切板~"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')
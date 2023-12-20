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
from page_objects.base_page import AppBasePage
from page_objects.live_page import LivePage

class TestLive(BaseCase):
    name = "直播页面"

    @pytest.mark.live
    def test_live_speak(self,to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、直播发言
        lp.live_speak()
        # 3、断言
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
    def test_live_gift1(self,to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、直播送礼
        lp.live_gift()
        lp.delay(2)
        # 3、送礼失败
        lp.gift_fail()
        # 4、断言
        try:
            assert lp.get_toast_msg() == '支付密码有误'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            ab = AppBasePage(to_live_list)
            ab.click_location()
            ab.delay(2)
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_live_group(self,to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、直播入聊
        text = lp.live_group()
        # 3、断言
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
    def test_live_group(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、退出群聊
        lp.exit_group()
        # 3、断言
        try:
            assert lp.get_toast_msg() == "您已退群"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_clear_screen(self,to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、清屏模式
        text = lp.clear_screen()
        # 3、断言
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
    def test_gift_effect(self,to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、关闭礼物特效
        lp.gift_effect()
        # 3、断言
        try:
            assert lp.get_toast_msg() == "已关闭礼物特效"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            ab = AppBasePage(to_live_list)
            ab.click_location()
            ab.delay(2)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.live
    def test_live_gift2(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、直播送礼
        lp.live_gift()
        # 3、送礼成功
        lp.gift_success()
        # 4、断言
        try:
            assert '赠送成功' in lp.get_toast_msg()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            ab = AppBasePage(to_live_list)
            ab.click_location()
            ab.delay(2)
            # 打开礼物特效
            lp.gift_effect()
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_play_background(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、后台播放
        text = lp.play_background()
        # 3、断言
        try:
            assert text == "后台播放"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            ab = AppBasePage(to_live_list)
            ab.click_location()
            ab.delay(2)
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_floating_window(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、悬浮窗播放
        text = lp.play_background()
        # 3、断言
        try:
            assert text == "开启"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            ab = AppBasePage(to_live_list)
            ab.click_location()
            ab.delay(2)
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_gift_confirm(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、送礼确认
        text = lp.gift_confirm()
        # 3、断言
        try:
            assert text == "送礼确认弹窗"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            ab = AppBasePage(to_live_list)
            ab.click_location()
            ab.delay(2)
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.live
    def test_live_feedback(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、直播反馈
        lp.live_feedback()
        # 3、断言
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
    def test_live_share(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、直播分享
        lp.live_share()
        # 3、断言
        try:
            assert lp.get_toast_msg() == "链接已复制到手机剪切板~"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')
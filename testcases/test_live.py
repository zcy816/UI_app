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

    @pytest.mark.run(order=39)
    @pytest.mark.live
    def test_live_speak(self,to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、违规发言
        lp.live_speak()
        # 3、断言
        try:
            assert lp.alert_message() == True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=40)
    @pytest.mark.live
    @pytest.mark.fail
    def test_gift_f(self,to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、直播送礼
        lp.live_gift()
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
            ab.delay(1)
            ab.click_location(540,1170)
            ab.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=41)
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

    @pytest.mark.run(order=42)
    @pytest.mark.live
    def test_exit_group(self, to_live_list):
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

    @pytest.mark.run(order=43)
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

    @pytest.mark.run(order=44)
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
            ab.click_location(540,1170)
            ab.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=45)
    @pytest.mark.success
    @pytest.mark.live
    def test_gift_s(self, to_live_list):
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
            ab.delay(1)
            ab.click_location(540,1170)
            ab.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=46)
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
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=47)
    @pytest.mark.live
    def test_floating_window(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、悬浮窗播放
        text = lp.floating_window()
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
            ab.delay(1)
            ab.click_location(540,1170)
            ab.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=48)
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
            ab.delay(1)
            ab.click_location(540,1170)
            ab.delay(1)
            # 打开礼物特效
            lp.gift_effect()
            ab.click_location(540,1170)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=49)
    @pytest.mark.live
    def test_standard_definition(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、清晰度
        lp.live_definition()
        # 3、切换标清
        lp.standard_definition()
        # 4、断言
        try:
            assert lp.get_toast_msg() == "已切换为标清"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            lp.delay(2)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=50)
    @pytest.mark.live
    def test_fluent_definition(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、切换流畅
        lp.fluent_definition()
        # 3、断言
        try:
            assert lp.get_toast_msg() == "已切换为流畅"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            lp.delay(2)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=51)
    @pytest.mark.live
    def test_original_definition(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、切换原画
        lp.original_definition()
        # 3、断言
        try:
            assert lp.get_toast_msg() == "已切换为原画"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            ab = AppBasePage(to_live_list)
            ab.click_location(540,1170)
            ab.delay(2)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=52)
    @pytest.mark.fail
    @pytest.mark.live
    def test_feedback_f(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、直播反馈
        lp.live_feedback_f()
        # 3、断言
        try:
            assert '六个字以上' in lp.get_toast_msg()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=53)
    @pytest.mark.success
    @pytest.mark.live
    def test_feedback_s(self, to_live_list):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_list)
        # 2、直播反馈
        lp.live_feedback_s()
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

    @pytest.mark.run(order=54)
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
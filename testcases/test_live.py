# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_live.py
# @Author:hejunrong
# @Time : 2023/11/6 20:14

import pytest
from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from page_objects.live_page import LivePage


class TestLive(BaseCase):
    name = "直播页面"

    @pytest.mark.run(order=48)
    @pytest.mark.live
    def test_live_speak(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_page)
        # 2、违规发言
        lp.live_speak("共产党")
        # 3、断言
        try:
            assert lp.alert_message() == True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 关闭礼物特效
            lp.close_gift_effect()
            # 收起列表
            ab = AppBasePage(to_live_page)
            ab.click_location(540, 1170)
            ab.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=49)
    @pytest.mark.live
    @pytest.mark.fail
    def test_gift_f(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_page)
        # 2、直播送礼
        lp.live_gift()
        # 3、送礼失败
        toast = lp.giving_gift_f()
        # 4、断言
        try:
            assert toast == '支付密码有误'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            ab = AppBasePage(to_live_page)
            ab.click_location(540, 1170)
            ab.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=50)
    @pytest.mark.success
    @pytest.mark.live
    def test_gift_s(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_page)
        # 2、直播送礼
        lp.live_gift()
        # 3、送礼成功
        toast = lp.giving_gift_s()
        # 4、断言
        try:
            assert '赠送成功' in toast
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 收起列表
            ab = AppBasePage(to_live_page)
            ab.click_location(540, 1170)
            ab.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=51)
    @pytest.mark.live
    def test_live_group(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_page)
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

    @pytest.mark.run(order=52)
    @pytest.mark.live
    def test_exit_group(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_page)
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

    @pytest.mark.run(order=53)
    @pytest.mark.fail
    @pytest.mark.live
    def test_jump_detailpage(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_page)
        # 2、详情页跳转
        text = lp.jump_detailpage()
        # 3、断言
        try:
            assert text == '详情'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=54)
    @pytest.mark.fail
    @pytest.mark.live
    def test_feedback_f(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_page)
        # 2、反馈失败
        toast = lp.live_feedback_f()
        # 3、断言
        try:
            assert toast == '请输入六个字以上的问题描述。'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            lp.delay(1)
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=55)
    @pytest.mark.success
    @pytest.mark.live
    def test_feedback_s(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_page)
        # 2、反馈成功
        toast = lp.live_feedback_s()
        # 3、断言
        try:
            assert toast == "感谢您的反馈"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=56)
    @pytest.mark.live
    def test_live_share(self, to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播内页
        lp = LivePage(to_live_page)
        # 2、直播分享
        toast = lp.live_share()
        # 3、断言
        try:
            assert toast == "链接已复制到手机剪切板~"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

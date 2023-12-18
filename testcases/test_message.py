# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_message.py
# @Author:hejunrong
# @Time : 2023/11/6 20:14

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.message_page import MessagePage

class TestMessage(BaseCase):
    name = "私信消息"
    # 后台发送两条私信

    @pytest.mark.run(order=12)
    @pytest.mark.message
    def test_view_message(self,to_message_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入消息列表
        mp = MessagePage(to_message_page)
        # 2、查看消息
        text1,text2 = mp.view_message()
        # 3、断言
        try:
            assert text1 > text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=13)
    @pytest.mark.message
    def test_delete_message(self, to_message_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入消息列表
        mp = MessagePage(to_message_page)
        # 2、删除消息
        mp.delete_message()
        # 3、断言
        try:
            assert mp.get_toast_msg() == "删除成功！"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=14)
    @pytest.mark.message
    def test_delete_all_message(self, to_message_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入消息列表
        mp = MessagePage(to_message_page)
        # 2、删除所有消息
        mp.delete_all_message()
        # 3、断言
        try:
            assert mp.get_toast_msg() == "删除成功！"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')
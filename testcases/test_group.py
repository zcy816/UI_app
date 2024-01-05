# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_group.py
# @Author:hejunrong
# @Time : 2023/11/6 20:14

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.Group_page import GroupPage

class TestGroup(BaseCase):
    name = "群聊页面"

    @pytest.mark.run(order=29)
    @pytest.mark.success
    @pytest.mark.IM
    def test_send_message(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('AUTO')
        # 3、发送消息
        gp.send_messages('test')
        gp.delay(3)
        # 4、断言
        try:
            assert gp.check_message() == True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=30)
    @pytest.mark.IM
    def test_withdraw_message(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊
        gp = GroupPage(to_group_page)
        # 2、撤回消息
        gp.delay(2)
        gp.withdraw_messages('test')
        # 3、断言
        try:
            assert gp.check_message() == False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=31)
    @pytest.mark.fail
    @pytest.mark.IM
    def test_violation_message(self, to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊
        gp = GroupPage(to_group_page)
        # 2、发送违规消息
        gp.send_messages('共产党')
        # 3、断言
        try:
            assert gp.alert_message() == True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=32)
    @pytest.mark.IM
    def test_delete_message(self, to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊
        gp = GroupPage(to_group_page)
        # 2、删除消息
        gp.delay(2)
        gp.delete_message('共产党')
        # 3、断言
        try:
            assert gp.alert_message() == False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=33)
    @pytest.mark.IM
    def test_send_emoji(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊
        gp = GroupPage(to_group_page)
        # 2、发送通用表情
        gp.send_emoji()
        # 3、断言
        try:
            assert gp.check_emoji() == True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=34)
    @pytest.mark.IM
    def test_withdraw_emoji(self, to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊
        gp = GroupPage(to_group_page)
        # 2、撤回通用表情
        gp.delay(3)
        gp.withdraw_emoji()
        # 3、断言
        try:
            assert gp.check_emoji() == False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=35)
    @pytest.mark.IM
    def test_add_emoji(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊
        gp = GroupPage(to_group_page)
        # 2、添加自定义表情
        gp.add_emoji()
        # 3、断言
        try:
            assert gp.get_toast_msg() == '成功添加1张图片到我的收藏'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=36)
    @pytest.mark.IM
    def test_delete_emoji(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊
        gp = GroupPage(to_group_page)
        # 2、删除自定义表情
        gp.delete_emoji()
        # 3、断言
        try:
            assert gp.get_toast_msg() == '成功删除1个表情'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=37)
    @pytest.mark.IM
    def test_send_picture(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊
        gp = GroupPage(to_group_page)
        # 2、发送图片
        gp.send_picture()
        # 3、断言
        try:
            assert gp.check_picture() == True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.run(order=38)
    @pytest.mark.IM
    def test_withdraw_picture(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊
        gp = GroupPage(to_group_page)
        # 2、撤回图片
        gp.delay(2)
        gp.withdraw_picture()
        # 3、断言
        try:
            assert gp.check_picture() == False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

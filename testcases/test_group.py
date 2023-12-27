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


    @pytest.mark.success
    @pytest.mark.group
    def test_send_message(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('测试05')
        # 3、发送消息
        gp.send_messages('halo')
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


    @pytest.mark.group
    def test_withdraw_message(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('测试05')
        # 3、撤回消息
        gp.delay(3)
        gp.withdraw_messages('halo')
        # 4、断言
        try:
            assert gp.check_message() == False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.fail
    @pytest.mark.group
    def test_violation_message(self, to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('测试05')
        # 3、发送违规消息
        gp.send_messages('习近平')
        # 4、断言
        try:
            assert gp.alert_message() == True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.group
    def test_delete_message(self, to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('测试05')
        gp.delay(3)
        # 3、删除消息
        gp.delete_message('习近平')
        # 4、断言
        try:
            assert gp.alert_message() == False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.group
    def test_send_emoji(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('测试05')
        # 3、发送通用表情
        gp.send_emoji()
        # 4、断言
        try:
            assert gp.check_emoji() == True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.group
    def test_send_emoji(self, to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('测试05')
        gp.delay(3)
        # 3、撤回通用表情
        gp.withdraw_emoji()
        # 4、断言
        try:
            assert gp.check_emoji() == False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.group
    def test_add_emoji(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('测试05')
        # 3、添加自定义表情
        gp.add_emoji()
        # 4、断言
        try:
            assert gp.get_toast_msg() == '成功添加1张图片到我的收藏'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.group
    def test_delete_customize_emoji(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('测试05')
        # 3、删除自定义表情
        gp.delete_emoji()
        # 4、断言
        try:
            assert gp.get_toast_msg() == '成功删除1个表情'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.group
    def test_send_picture(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('测试05')
        # 3、发送图片
        gp.send_picture()
        # 4、断言
        try:
            assert gp.check_picture() == True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.group
    def test_send_picture(self,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表页
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name('测试05')
        gp.delay(3)
        # 3、撤回图片
        gp.withdraw_picture()
        # 4、断言
        try:
            assert gp.check_picture() == False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    # @pytest.mark.group
    # def test_integral_gift(self,to_group_page):
    #     self.logger.info('================ {} 开始测试================')
    #     # 1、进入群聊列表页
    #     gp = GroupPage(to_group_page)
    #     # 2、进入群聊
    #     gp.select_group_by_name('测试05')
    #     # 3、进入群聊详情页
    #     gp.enter_group_detail()
    #     # 4、领取积分礼包
    #     gp.integral_gift()
    #     # 5、断言
    #     try:
    #         assert gp.get_toast_msg() == '领取礼包成功！'or '未满足条件或已过期'
    #     except AssertionError as e:
    #         self.logger.error('{}测试失败'.format(self.name))
    #         raise e
    #     else:
    #         self.logger.info('{}测试成功'.format(self.name))
    #     finally:
    #         self.logger.info('================ {} 测试结束================')
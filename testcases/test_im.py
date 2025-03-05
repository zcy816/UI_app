# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_im.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:14

import pytest
import allure
from common.base_case import BaseCase
from page_objects.IM_page import IMPage


@pytest.mark.IM
@allure.feature('群聊功能')
class TestIM(BaseCase):
    name = "群聊功能"

    @pytest.mark.run(order=12)
    @allure.title('发送消息')
    def test_send_message(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、发送消息
        im.send_messages('test')
        # 3、断言
        try:
            assert im.check_element(element_type='message', content='test') is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=13)
    @allure.title('撤回消息')
    def test_withdraw_message(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、撤回消息
        im.handle_message(msg='test', action='withdraw', msg_type='text')
        # 3、断言
        try:
            assert im.check_element(element_type='message', content='test') is False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=14)
    @pytest.mark.fail
    @allure.title('发送违规消息')
    def test_violation_message(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、发送违规消息
        im.send_messages('共产党')
        # 3、断言
        try:
            assert im.check_element(element_type='alert') is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=15)
    @allure.title('删除违规消息')
    def test_delete_message(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、删除消息
        im.handle_message(msg='共产党', action='delete', msg_type='text')
        # 3、断言
        try:
            assert im.check_element(element_type='alert') is False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=16)
    @allure.title('发送通用表情')
    def test_send_emoji(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、发送通用表情
        im.send_messages('[可爱]')
        # 3、断言
        try:
            assert im.check_element(element_type='message', content='[可爱]') is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=17)
    @allure.title('撤回表情')
    def test_withdraw_emoji(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、撤回通用表情
        im.handle_message(msg='[可爱]', action='withdraw', msg_type='text')
        # 3、断言
        try:
            assert im.check_element(element_type='message', content='[可爱]') is False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=18)
    @allure.title('添加自定义表情')
    def test_add_emoji(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、添加自定义表情
        toast = im.add_emoji()
        # 3、断言
        try:
            assert '成功添加' in toast or toast == '已添加该图片'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            im.delay(3)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=19)
    @allure.title('删除自定义表情')
    def test_delete_emoji(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、删除自定义表情
        toast = im.delete_emoji()
        # 3、断言
        try:
            assert toast == '成功删除1个表情'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=20)
    @allure.title('发送图片')
    def test_send_picture(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、发送图片
        im.send_picture()
        # 3、断言
        try:
            assert im.check_element(element_type='picture') is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=21)
    @allure.title('撤回图片')
    def test_withdraw_picture(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        im = IMPage(to_im_page)
        # 2、撤回图片
        im.handle_message(action='withdraw', msg_type='picture')
        # 3、断言
        try:
            assert im.check_element(element_type='picture') is False
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

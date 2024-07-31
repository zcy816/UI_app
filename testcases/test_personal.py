# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_personal.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:14

import pytest
import allure
from common.base_case import BaseCase
from page_objects.personal_page import PersonalPage


@pytest.mark.person
@allure.feature('个人主页')
class TestPersonal(BaseCase):
    name = "个人主页"

    @pytest.mark.run(order=14)
    @allure.title('发布的')
    def test_personal_release(self, to_personal_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入个人主页
        pp = PersonalPage(to_personal_page)
        # 2、发布的
        pp.personal_release()
        # 3、断言
        try:
            assert pp.check_content() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=15)
    @allure.title('点赞的')
    def test_personal_like(self, to_personal_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入个人主页
        pp = PersonalPage(to_personal_page)
        # 2、点赞的
        pp.personal_like()
        # 3、断言
        try:
            assert pp.check_content() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=16)
    @allure.title('回复的')
    def test_personal_reply(self, to_personal_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入个人主页
        pp = PersonalPage(to_personal_page)
        # 2、回复的
        pp.personal_reply()
        # 3、断言
        try:
            assert pp.check_content() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=17)
    @allure.title('玩过的')
    def test_personal_played(self, to_personal_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入个人主页
        pp = PersonalPage(to_personal_page)
        # 2、玩过的
        pp.personal_played()
        # 3、断言
        try:
            assert pp.check_played() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

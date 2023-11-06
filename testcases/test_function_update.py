# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_function_update.py
# @Author:hejunrong
# @Time : 2023/11/2 10:10

import allure
import pytest
import settings
from common.base_case import BaseCase
from page_objects.function_update import FunctionUpdate

class TestDownload(BaseCase):
    name = "指定功能强更"


    @pytest.mark.update
    def test_monthcard_update(self,to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡页面
        fu = FunctionUpdate(to_monthcard_page)
        # 2、功能强更
        text = fu.function_update()
        # 3、断言
        try:
            assert  text == '就不升级'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.update
    def test_signin_update(self, to_signin_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入签到页面
        fu = FunctionUpdate(to_signin_page)
        # 2、功能强更
        text = fu.function_update()
        # 3、断言
        try:
            assert text == '就不升级'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.update
    def test_award_update(self, to_trial_award_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入试玩有奖页面
        fu = FunctionUpdate(to_trial_award_page)
        # 2、功能强更
        text = fu.function_update()
        # 3、断言
        try:
            assert text == '就不升级'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')
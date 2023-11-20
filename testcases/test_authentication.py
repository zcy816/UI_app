# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_authentication.py
# @Author:hejunrong
# @Time : 2023/10/30 15:58

import allure
import pytest
import settings
from appium import webdriver
from common.base_case import BaseCase
from page_objects.authentication import Authentication
from page_objects.community_page import CommunityPage
from page_objects.payment_page import PaymentPage
from page_objects.live_page import LivePage
from page_objects.Group_page import GroupPage
from common.excel_handler import ExcelHandle

F_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'authentication_fail_cases')
S_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'authentication_success_cases')

class TestAuthentication(BaseCase):
    name = "实名认证"


    @pytest.mark.fail
    @pytest.mark.parametrize('case', F_cases)
    def test_fail_authentication(self,case, to_authentication_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入设置页面
        A = Authentication(to_authentication_page)
        # 2、实名认证
        A.to_authentication(**eval(case['request_data']))
        # 3、断言
        try:
            assert case['error_msg'] in A.get_toast_msg()
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_settings_authentication(self,case,to_authentication_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入设置页面
        A = Authentication(to_authentication_page)
        # 2、实名认证
        text = A.to_authentication(**eval(case['request_data']))
        # 3、返回个人中心
        A.back_to_person()
        # 4、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')


    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_award_authentication(self,case,to_trial_award_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入试玩有奖页面
        A = Authentication(to_trial_award_page)
        # 2、实名认证
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))
        # 3、返回个人中心
        A.back_to_person()
        # 4、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_monthcard_authentication(self,case,to_monthcard_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入月卡页面
        pp = PaymentPage(to_monthcard_page)
        # 2、月卡购买
        pp.monthcard_Alipay()
        # 3、实名认证
        A = Authentication(to_monthcard_page)
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))
        # 5、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_signin_authentication(self,case,to_signin_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入签到页面
        A = Authentication(to_signin_page)
        # 2、实名认证
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))
        # 3、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_cloud_authentication(self,case,to_cloudgame_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入云玩页面
        A = Authentication(to_cloudgame_page)
        # 2、实名认证
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))
        # 3、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_community_create_authentication(self,case,to_community_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入玩家圈子
        cp = CommunityPage(to_community_page)
        # 2、新建帖子
        cp.create_post()
        # 3、实名认证
        A = Authentication(to_community_page)
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))
        # 4、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_community_comment_authentication(self,case,to_community_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入玩家圈子
        cp = CommunityPage(to_community_page)
        # 2、评论内容
        cp.comment_post()
        # 3、实名认证
        A = Authentication(to_community_page)
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))
        # 4、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_live_speak_authentication(self,case,list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播
        lp = LivePage(list_to_live_page)
        lp.list_to_live()
        # 2、直播发言
        lp.live_speak()
        # 3、实名认证
        A = Authentication(list_to_live_page)
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))

        # 3、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_live_gift_authentication(self,case,list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播
        lp = LivePage(list_to_live_page)
        lp.list_to_live()
        # 2、直播送礼
        lp.live_gift()
        # 3、实名认证
        A = Authentication(list_to_live_page)
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))
        # 5、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_live_group_authentication(self,case,list_to_live_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入直播
        lp = LivePage(list_to_live_page)
        lp.list_to_live()
        # 2、直播入群
        lp.live_group()
        # 3、实名认证
        A = Authentication(list_to_live_page)
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))
        # 4、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_group_create_authentication(self,case,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表
        gp = GroupPage(to_group_page)
        # 2、创建群聊
        gp.create_group()
        # 3、实名认证
        A = Authentication(to_group_page)
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))
        # 5、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

    @pytest.mark.success
    @pytest.mark.parametrize('case', S_cases)
    def test_group_send_authentication(self,case,to_group_page):
        self.logger.info('================ {} 开始测试================')
        # 1、进入群聊列表
        gp = GroupPage(to_group_page)
        # 2、进入群聊
        gp.select_group_by_name(name='测试合并10')
        # 3、发送消息
        gp.send_messages('自动化测试')
        # 4、实名认证
        A = Authentication(to_group_page)
        A.authentication_popur()
        text = A.to_authentication(**eval(case['request_data']))
        # 5、断言
        try:
            assert text == '恭喜你，验证成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('================ {} 测试结束================')

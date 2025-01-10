# !/usr/bin/env python3.8
# encoding:utf-8
# Time:2024/12/19 11:39 
# Author:Test-hejunrong
# File:test_my_page.py
# Software:PyCharm

import pytest
import allure
from common.base_case import BaseCase
from page_objects.My_page import MyPage
from page_objects.personal_page import PersonalPage


@pytest.mark.mypage
@allure.feature('我的页面')
class TestMyPage(BaseCase):
    name = "我的页面"

    @pytest.mark.run(order=28)
    @allure.title('联系客服')
    def test_service(self, to_my_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我的页面
        mp = MyPage(to_my_page)
        # 2、进入联系客服，查看页面
        text = mp.enter_service_page()
        # 3、断言
        try:
            assert '输入消息' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 关闭联系客服悬浮球
            mp.close_service_float()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=29)
    @allure.title('代金券')
    def test_voucher(self, to_my_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我的页面
        mp = MyPage(to_my_page)
        # 2、进入代金券页面，查看代金券
        text1, text2, text3 = mp.enter_voucher_page()
        # 3、断言
        try:
            assert text1 == '待使用' and text2 == '已使用' and text3 == '已过期'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            mp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=30)
    @allure.title('查看消息')
    def test_view_message(self, to_my_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我的页面
        mp = MyPage(to_my_page)
        # 2、进入消息列表，查看消息
        text = mp.enter_message_page()
        # 3、断言
        try:
            assert text == '删除'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=31)
    @allure.title('删除消息')
    def test_delete_message(self, to_my_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我的页面
        mp = MyPage(to_my_page)
        # 2、进入消息列表，删除消息
        toast = mp.delete_message()
        # 3、断言
        try:
            assert toast == '删除成功'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            mp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=32)
    @allure.title('设置')
    def test_setting(self, to_my_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我的页面
        mp = MyPage(to_my_page)
        # 2、进入设置
        text = mp.enter_settings_page()
        # 3、断言
        try:
            assert text == '设置'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            mp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=33)
    @allure.title('我玩过的')
    def test_played(self, to_my_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我的页面
        mp = MyPage(to_my_page)
        # 2、查看我玩过的游戏
        text = mp.enter_played_page()
        # 3、断言
        try:
            assert text == '下载' or text == '打开'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=34)
    @allure.title('预约游戏')
    def test_reserve(self, to_my_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我的页面
        mp = MyPage(to_my_page)
        # 2、预约游戏
        text = mp.reserve_game()
        # 3、断言
        try:
            assert text == '未上线'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=35)
    @allure.title('取消预约')
    def test_cancel_reserve(self, to_my_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入我的页面
        mp = MyPage(to_my_page)
        # 2、取消预约
        text = mp.cancel_reserve()
        # 3、断言
        try:
            assert text == '去预约'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=36)
    @allure.title('个人主页-玩过的')
    def test_personal_played(self, to_personal_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入个人主页
        pp = PersonalPage(to_personal_page)
        # 2、玩过的
        text = pp.personal_played()
        # 3、断言
        try:
            assert text == '下载' or text == '打开'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=37)
    @allure.title('个人主页-发布的')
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

    @pytest.mark.run(order=38)
    @allure.title('个人主页-点赞的')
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

    @pytest.mark.run(order=39)
    @allure.title('个人主页-回复的')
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
            # 返回APP首页
            pp.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

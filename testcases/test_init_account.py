# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_init_account.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:13

import pytest
import allure
from common.base_case import BaseCase
from page_objects.init_account_page import InitAccountPage


@pytest.mark.init
@pytest.mark.skip(reason="交易重构影响开局号相关功能")
@allure.feature('开局号相关')
class TestInitAccount(BaseCase):
    name = "开局号相关"

    @pytest.mark.run(order=72)
    @allure.title('查看开局号默认区服和角色')
    def test_view_default(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、详情页进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、查看开局号默认区服和角色
        text1, text2 = iap.view_default()
        # 3、断言
        try:
            assert "Q248" in text1, "未分类" in text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            iap.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=73)
    @allure.title('群聊公告跳转开局号')
    def test_notice_to_init(self, to_im_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入群聊
        iap = InitAccountPage(to_im_page)
        # 2、群聊公告跳转开局号
        text1, text2 = iap.notice_to_init()
        # 3、断言
        try:
            assert "Q248" in text1, "未分类" in text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=74)
    @allure.title('区服筛选')
    def test_select_district(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、区服筛选
        text1, text2 = iap.select_district("Q247")
        # 3、断言
        try:
            assert text1 == text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=75)
    @pytest.mark.success
    @allure.title('角色筛选成功')
    def test_role_finish(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、角色筛选
        iap.select_role("龙姬")
        # 3、完成
        text = iap.role_finish()
        # 4、断言
        try:
            assert "龙姬" in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=76)
    @pytest.mark.fail
    @allure.title('角色筛选失败')
    @allure.description("筛选不可选的角色")
    def test_role_not_optional(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、角色筛选
        iap.select_role("黑骑士")
        # 3、不可选角色
        toast = iap.not_optional_role()
        # 3、断言
        try:
            assert toast == "暂时没有同时满足这些分类的小号哦"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=77)
    @pytest.mark.fail
    @allure.title('角色重置失败')
    @allure.description("点击弹窗外的区域")
    def test_role_extra(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、角色筛选
        iap.select_role("龙姬")
        # 2、角色重置-弹窗外
        text = iap.role_extra()
        # 4、断言
        try:
            assert "龙姬" in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=78)
    @pytest.mark.success
    @allure.title('角色重置成功')
    def test_role_reset(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、角色筛选
        iap.select_role("龙姬")
        # 3、角色重置
        text = iap.role_reset()
        # 4、断言
        try:
            assert "未选择" in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回首页
            iap.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=79)
    @allure.title('添加上架提醒')
    def test_list_remind(self, to_init_remind_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号上架提醒页面
        iap = InitAccountPage(to_init_remind_page)
        # 2、添加上架提醒
        text1, text2 = iap.add_remind("Q248", "龙姬")
        # 3、断言
        try:
            assert text1 == "龙姬", "Q248" in text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=80)
    @pytest.mark.fail
    @allure.title('修改上架提醒失败')
    @allure.description("关闭修改页面")
    def test_modify_remind_close(self, to_init_remind_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号上架提醒页面
        iap = InitAccountPage(to_init_remind_page)
        # 2、修改上架提醒
        iap.modify_remind("Q248", "黑骑士")
        # 3、关闭修改
        text1, text2 = iap.close_modify_remind()
        # 4、断言
        try:
            assert text1 == "龙姬", "Q248" in text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=81)
    @pytest.mark.success
    @allure.title('修改上架提醒成功')
    def test_modify_remind_finish(self, to_init_remind_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号上架提醒页面
        iap = InitAccountPage(to_init_remind_page)
        # 2、修改上架提醒
        iap.modify_remind("Q248", "黑骑士")
        # 3、完成修改
        text1, text2 = iap.finish_modify_remind()
        # 4、断言
        try:
            assert text1 == "黑骑士", "Q248" in text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=82)
    @allure.title('删除上架提醒')
    def test_delete_remind(self, to_init_remind_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号上架提醒页面
        iap = InitAccountPage(to_init_remind_page)
        # 2、删除上架提醒
        text = iap.delete_remind()
        # 3、断言
        try:
            assert text == "您还没有添加上架提醒"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=83)
    @allure.title('查看规则说明')
    def test_init_rule(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、查看规则说明
        text1, text2 = iap.view_rule()
        # 3、断言
        try:
            assert "未成年" in text1, "龙姬" in text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=84)
    @allure.title('查看开局号详情内容')
    def test_view_init_details(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、查看开局号详情内容
        init = iap.view_role_details()
        # 3、断言
        try:
            assert init is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 重启APP
            iap.restart_app()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=85)
    @allure.title('查看开局号规则')
    def test_view_payment_rule(self, to_init_payment):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号支付页面
        iap = InitAccountPage(to_init_payment)
        # 2、查看规则说明
        text = iap.view_payment_rule()
        # 3、断言
        try:
            assert "未成年" in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=86)
    @pytest.mark.fail
    @allure.title('查看未支付订单')
    def test_init_not_payment(self, to_init_payment):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号支付页面
        iap = InitAccountPage(to_init_payment)
        # 2、待支付订单
        text = iap.payment_order()
        # 3、断言
        try:
            assert text == "待支付"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=87)
    @pytest.mark.fail
    @allure.title('未完成支付提醒弹窗')
    def test_init_payment_remind(self, to_init_details):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号详情页
        iap = InitAccountPage(to_init_details)
        # 2、未完成支付提醒弹窗
        text = iap.payment_remind()
        # 3、断言
        try:
            assert "尚未支付完成的订单" in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回APP首页
            iap.return_home()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

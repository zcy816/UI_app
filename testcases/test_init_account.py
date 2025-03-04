# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_init_account.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 20:13

import pytest
import allure
import settings
from common.base_case import BaseCase
from page_objects.navigation_page import NavigationPage
from page_objects.Game_page import GamePage
from page_objects.init_account_page import InitAccountPage
from page_objects.payment_page import PaymentPage
from common.excel_handler import ExcelHandle

init_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'init_account_data')

@pytest.mark.init
@allure.feature('开局号功能')
class TestInitAccount(BaseCase):
    name = "开局号功能"

    @pytest.mark.run(order=62)
    @allure.title('查看规则说明')
    def test_init_rule(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、查看规则说明
        text = iap.view_rule()
        # 3、断言
        try:
            assert "未成年用户无法获取开局号" in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=63)
    @allure.title('添加上架提醒')
    def test_add_remind(self, to_init_page):
        self.logger.info('\n================<{}>开始测x试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、查看区服
        num = int(iap.get_district())
        # 3、进入开局号上架提醒页面
        iap.enter_remind_page()
        # 4、添加上架提醒
        text1, text2 = iap.add_remind(f"极速{num+5}服", "任意角色")
        # 5、断言
        try:
            assert f"极速{num+5}服" in text1 and text2 == "任意角色"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=64)
    @pytest.mark.success
    @allure.title('修改上架提醒')
    def test_modify_remind(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号上架提醒页面
        iap = InitAccountPage(to_init_page)
        # 2、查看区服
        num = int(iap.get_district())
        # 3、修改上架提醒
        text1, text2 = iap.modify_remind(f"极速{num-1}服", "古榕")
        # 4、断言
        try:
            assert f"极速{num-1}服" in text1 and text2 == "古榕"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 删除上架提醒
            iap.delete_remind()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=65)
    @pytest.mark.fail
    @allure.title('筛选不可选的角色')
    def test_role_not_optional(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、角色筛选
        iap.select_role("古榕")
        # 3、不可选角色
        toast = iap.not_optional_role()
        # 4、断言
        try:
            assert toast == "暂时没有同时满足这些分类的小号哦"
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=66)
    @pytest.mark.success
    @allure.title('角色筛选成功')
    def test_role_finish(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、角色筛选
        iap.select_role("海魔鬼")
        # 3、完成
        text = iap.role_finish()
        # 4、断言
        try:
            assert "海魔鬼" in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=67)
    @allure.title('区服筛选')
    def test_select_district(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、查看区服
        num = int(iap.get_district())
        # 3、区服筛选
        text1, text2 = iap.select_district(f"极速{num-2}服")
        # 4、断言
        try:
            assert text1 == text2
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=68)
    @pytest.mark.skipif(reason='数量有限，暂不测试')
    @allure.title('免费领取开局号')
    def test_free_init_account(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、进入开局号详情页
        text1, text2 = iap.enter_init_details("0.00")
        # 3、领取免费开局号
        text3, text4 = iap.free_init_account()
        # 3、断言
        try:
            assert text1 == '新服首单' and text2 == '立即领取' and text3 == text4
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回开局号列表
            np = NavigationPage(to_init_page)
            np.switch_navigation('游戏')
            gp = GamePage(to_init_page)
            gp.enter_details_page(**eval(init_data[0]['request_data']))
            gp.enter_init_account()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=69)
    @allure.title('购买开局号')
    def test_buy_init_account(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、进入开局号详情页
        text1, text2 = iap.enter_init_details("8.00")
        # 3、购买开局号
        text3 = iap.buy_init_account()
        # 4、支付流程
        pp = PaymentPage(to_init_page)
        pp.init_purchase()
        pp.payment_channels()
        pp.return_app()
        pp.return_home()
        # 5、查看待支付订单
        text4 = iap.view_payment_order()
        # 6、断言
        try:
            assert text1 == '非新服首单' and text2 == '立即购买' and text3 == '首次购买' and text4 == '待支付'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回开局号列表
            np = NavigationPage(to_init_page)
            np.switch_navigation('游戏')
            gp = GamePage(to_init_page)
            gp.enter_details_page(**eval(init_data[0]['request_data']))
            gp.enter_init_account()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @pytest.mark.run(order=70)
    @pytest.mark.fail
    @allure.title('二次购买')
    def test_buy_init_account_second(self, to_init_page):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入开局号列表
        iap = InitAccountPage(to_init_page)
        # 2、进入开局号详情页
        text1, text2 = iap.enter_init_details("8.00")
        # 3、购买开局号
        text3 = iap.buy_init_account()
        # 4、支付流程
        pp = PaymentPage(to_init_page)
        pp.init_purchase()
        pp.payment_channels()
        pp.return_app()
        pp.return_home()
        # 5、查看待支付订单
        text4 = iap.view_payment_order()
        # 6、断言
        try:
            assert text1 == '非新服首单' and text2 == '立即购买' and text3 == '继续购买' and text4 == '待支付'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除第三方支付进程
            pm = PaymentPage(to_init_page)
            pm.clear_payment_process()
            pm.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

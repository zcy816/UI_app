# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: test_trade_page.py
# @Author: Test-hejunrong
# @Time: 2025/2/19 15:33

import pytest
import allure
import settings
from common.base_case import BaseCase
from page_objects.payment_page import PaymentPage
from page_objects.Trade_page import TradePage
from page_objects.navigation_page import NavigationPage
from page_objects.login_page import LoginPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from common.excel_handler import ExcelHandle

U_cases = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'user_success_cases')
U_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'special_account_data')
G_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'game_name_data')

@pytest.mark.run(order=17)
@pytest.mark.trade
@allure.feature('交易功能')
class TestTradePage(BaseCase):
    name = "交易功能"

    @allure.title('查看规则')
    def test_role_rule(self, to_trade_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易
        tp = TradePage(to_trade_page, udid)
        # 2、查看平台交易规则
        text = tp.view_role_rule()
        # 3、断言
        try:
            assert text == '平台交易规则'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('查看交易消息')
    def test_trade_message(self, to_trade_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易
        tp = TradePage(to_trade_page, udid)
        # 2、查看交易消息
        text = tp.view_trade_message()
        # 3、断言
        try:
            assert text == '暂无私聊消息' or text == '暂无交易消息'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('查看成交记录')
    def test_transaction_records(self, to_trade_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易
        tp = TradePage(to_trade_page, udid)
        # 2、查看成交记录
        text = tp.view_transaction_records()
        # 3、断言
        try:
            assert '游戏充值' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 退出登录
            np = NavigationPage(to_trade_page, udid)
            np.switch_navigation('我的')
            mp = MyPage(to_trade_page, udid)
            mp.enter_settings_drawer()
            sp = SettingsPage(to_trade_page, udid)
            sp.logout()
            # 登录无小号出售账号
            mp.enter_login_page()
            lg = LoginPage(to_trade_page, udid)
            lg.user_login(**eval([row for row in U_data if row.get('title') == '无可用出售小号'][0]['request_data']))
            np.switch_navigation('交易')
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('无出售小号')
    def test_no_role_sell(self, to_trade_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易出售页面
        tp = TradePage(to_trade_page, udid)
        tp.enter_sell_page()
        # 2、查看出售页面
        text = tp.check_sell_role()
        # 3、断言
        try:
            assert text == '帐号无出售小号'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 退出登录
            np = NavigationPage(to_trade_page, udid)
            np.switch_navigation('我的')
            mp = MyPage(to_trade_page, udid)
            mp.enter_settings_drawer()
            sp = SettingsPage(to_trade_page, udid)
            sp.logout()
            # 登录限制出售账号
            mp.enter_login_page()
            lg = LoginPage(to_trade_page, udid)
            lg.user_login(**eval([row for row in U_data if row.get('title') == '限制出售小号'][0]['request_data']))
            np.switch_navigation('交易')
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('限制出售小号')
    def test_limited_sell(self, to_trade_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易出售页面
        tp = TradePage(to_trade_page, udid)
        # 2、查看出售页面
        tp.enter_sell_page()
        # 3、断言
        try:
            assert tp.check_limited_sell_role() is True
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 退出登录
            np = NavigationPage(to_trade_page, udid)
            np.switch_navigation('我的')
            mp = MyPage(to_trade_page, udid)
            mp.enter_settings_drawer()
            sp = SettingsPage(to_trade_page, udid)
            sp.logout()
            # 登录禁止购买/出售账号
            mp.enter_login_page()
            lg = LoginPage(to_trade_page, udid)
            lg.user_login(**eval([row for row in U_data if row.get('title') == '禁止购买/出售小号'][0]['request_data']))
            np.switch_navigation('交易')
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('禁止出售小号')
    def test_forbid_sell(self, to_trade_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易出售页面
        tp = TradePage(to_trade_page, udid)
        # 2、查看出售页面
        tp.enter_sell_page()
        # 3、断言
        text = tp.check_forbid_trade_role()
        try:
            assert text == '账号交易违规'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 进入交易购买页面
            tp.enter_buy_page()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('禁止购买小号')
    def test_forbid_buy(self, to_trade_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易出售页面
        tp = TradePage(to_trade_page, udid)
        # 2、查看出售页面
        tp.enter_sell_page()
        # 3、断言
        text = tp.check_forbid_trade_role()
        try:
            assert text == '账号交易违规'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 退出登录
            np = NavigationPage(to_trade_page, udid)
            np.switch_navigation('我的')
            mp = MyPage(to_trade_page, udid)
            mp.enter_settings_drawer()
            sp = SettingsPage(to_trade_page, udid)
            sp.logout()
            # 登录账号
            mp.enter_login_page()
            lg = LoginPage(to_trade_page, udid)
            lg.user_login(**eval([row for row in U_cases if row.get('title') == '账号密码登录'][0]['request_data']))
            np.switch_navigation('交易')
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('搜索出售小号')
    def test_search_role_sell(self, to_trade_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易出售页面
        tp = TradePage(to_trade_page, udid)
        tp.enter_sell_page()
        # 2、出售页面搜索角色
        text = tp.search_role_trade(**eval([row for row in G_data if row.get('title') == '开局号/放心玩'][0]['request_data']))
        # 3、断言
        try:
            assert text == '搜索正常'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 返回交易购买列表
            tp.return_home()
            tp.enter_buy_page()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('小号筛选')
    def test_role_filter(self, to_trade_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易
        tp = TradePage(to_trade_page, udid)
        # 2、小号筛选
        text = tp.filter_role()
        # 3、断言
        try:
            assert text == '小号筛选正常'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('求购小号')
    def test_start_ask_buy(self, to_trade_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入交易
        tp = TradePage(to_trade_page, udid)
        # 2、求购小号
        text = tp.ask_buy_role()
        # 3、断言
        try:
            assert '已达上限' in text or '您有正在生效的求购信息' in text or text == '求购中'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 取消求购
            tp.cancel_ask_buy()
            # 重置筛选
            tp.enter_buy_page()
            tp.clear_filter()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('收藏小号')
    def test_collect_role(self, to_role_details_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入角色详情页
        tp = TradePage(to_role_details_page, udid)
        # 2、收藏小号
        text = tp.collect_role()
        # 3、断言
        try:
            assert '收藏记录' in text
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 取消收藏
            tp.cancel_collect_role()
            # 回到角色详情页
            tp.enter_buy_page()
            tp.clear_filter()
            tp.delay(1)
            tp.enter_role_details()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('购买角色')
    def test_buy_role(self, to_role_details_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入角色详情页
        tp = TradePage(to_role_details_page, udid)
        # 2、购买角色
        text1 = tp.buy_role()
        # 3、支付流程
        pp = PaymentPage(to_role_details_page, udid)
        pp.trade_purchase()
        pp.payment_channels()
        pp.return_app()
        pp.return_home()
        # 4、查看待支付订单
        text2 = tp.view_payment_order()
        # 5、断言
        try:
            assert text1 == '首次购买' and text2 == '待支付'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 回到角色详情页
            tp.enter_buy_page()
            tp.enter_role_details()
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

    @allure.title('二次购买')
    def test_second_buy(self, to_role_details_page, udid):
        self.logger.info('\n================<{}>开始测试================'.format(self.name))
        # 1、进入角色详情页
        tp = TradePage(to_role_details_page, udid)
        # 2、二次购买
        text1 = tp.buy_role()
        # 3、支付流程
        pp = PaymentPage(to_role_details_page, udid)
        pp.trade_purchase()
        pp.payment_channels()
        pp.return_app()
        pp.return_home()
        # 4、查看待支付订单
        text2 = tp.view_payment_order()
        # 5、断言
        try:
            assert text1 == '继续购买' and text2 == '待支付'
        except AssertionError as e:
            self.logger.error('{}测试失败'.format(self.name))
            raise e
        else:
            self.logger.info('{}测试成功'.format(self.name))
        finally:
            # 清除第三方支付进程
            pm = PaymentPage(to_role_details_page, udid)
            pm.clear_payment_process()
            pm.delay(1)
            self.logger.info('\n================<{}>测试结束================'.format(self.name))

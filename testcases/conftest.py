# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/15 16:10
# Author:xiaobin
# File:conftest.py
# Software:PyCharm

import time
import pytest
from appium import webdriver

import settings
from page_objects.navigation_page import NavigationPage
from page_objects.login_page import LoginPage
from page_objects.My_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.Game_page import GamePage
from page_objects.Recovery_page import RecoveryPage
from page_objects.Group_page import GroupPage
from common.excel_handler import ExcelHandle

G_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'gamedata')
for download_data in G_data:
    break

@pytest.fixture(scope='class')
def driver():
    """
    打开APP
    :return:
    """
    with webdriver.Remote(
            settings.APPIUM_SERVER_HOST,
            desired_capabilities=settings.DESIRED_CAPS) as session:
        yield session


@pytest.fixture(scope='class')
def to_login_page(driver):
    """
    进入到登录页面
    :param driver:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入登录页面
    mp = MyPage(driver)
    mp.enter_login_page()
    yield driver


@pytest.fixture(scope='class')
def to_code_page(driver):
    """
    进入到验证码页面
    :param driver:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入登录页面
    mp = MyPage(driver)
    mp.enter_login_page()
    lg = LoginPage(driver)
    lg.mobilephone_login(**settings.TEST_PHONE)
    yield driver


@pytest.fixture(scope='class')
def login_driver(driver):
        # 1、进入我的页面
        np = NavigationPage(driver)
        np.switch_navigation('我的')
        mp = MyPage(driver)
        a = mp.is_login()
        lp = LoginPage(driver)
        if a == True:
            mp.enter_login_page()
            lp.login(**settings.TEST_USER)
            lp.delay(2)
        else:
            pass
        # 2、进入登录页面
        yield driver

# @pytest.fixture(scope='class')
# def login_in_driver(driver):
#     """
#     登录前置
#     :return:
#     """
#     # 1、进入我的页面
#     np = NavigationPage(driver)
#     np.switch_navigation('我的')
#     # 2、进入登录页面
#     mp = MyPage(driver)
#     mp.enter_login_page()
#     # 3、输入账号密码登录
#     lg = LoginPage(driver)
#     lg.login('we123', '123456')
#     yield driver

@pytest.fixture(scope='class')
def to_download_page(driver):
    """
    进入到游戏下载页面
    :param driver:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入游戏下载页面
    mp = MyPage(driver)
    mp.enter_download_page()
    yield driver


@pytest.fixture(scope='class')
def to_settings_page(driver):
    """
    进入到设置页面
    :param driver:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入设置页面
    mp = MyPage(driver)
    mp.enter_settings_page()
    yield driver


@pytest.fixture(scope='class')
def to_authentication_page(driver):
    """
    设置进入到实名认证页面
    :param driver:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入设置页面
    mp = MyPage(driver)
    mp.enter_settings_page()
    # 3、进入实名认证页面
    sp = SettingsPage(driver)
    sp.security()
    yield driver


@pytest.fixture(scope='class')
def to_message_page(driver):
    """
    进入到消息列表
    :param driver:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入消息列表
    mp = MyPage(driver)
    mp.enter_message_page()
    yield driver


@pytest.fixture(scope='class')
def to_homepage(driver):
    """
    进入个人主页
    :param driver:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入个人主页
    mp = MyPage(driver)
    mp.enter_homepage()
    yield driver


@pytest.fixture(scope='class')
def to_vouchers_page(driver):
    """
    个人中心进入代金券页面
    :param driver:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入代金券页面
    mp = MyPage(driver)
    mp.enter_vouchers_page()
    yield driver


@pytest.fixture(scope='class')
def monthcard_to_vouchers_page(driver):
    """
    月卡进入代金券页面
    :param driver:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入代金券页面
    mp = MyPage(driver)
    mp.monthcard_enter_vouchers_page()
    yield driver


@pytest.fixture(scope='class')
def to_recharge_page(driver):
    """
    进入余额充值页面
    :param driver:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入余额充值页面
    mp = MyPage(driver)
    mp.enter_recharge_page()
    yield driver


@pytest.fixture(scope='class')
def to_monthcard_page(driver):
    """
    个人中心进入到月卡页面
    :param driver:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入月卡页面
    mp = MyPage(driver)
    mp.enter_monthcard_page()
    yield driver


@pytest.fixture(scope='class')
def to_service_page(driver):
    """
    个人中心进入到联系客服页面
    :param driver:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入联系客服页面
    mp = MyPage(driver)
    mp.enter_service_page()
    yield driver


@pytest.fixture(scope='class')
def to_trial_award_page(driver):
    """
    进入到试玩有奖页面
    :param driver:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入试玩有奖页面
    mp = MyPage(driver)
    mp.enter_trial_award_page()
    yield driver


@pytest.fixture(scope='class')
def to_reservation_page(driver):
    """
    点击个人中心-预约的
    :param driver:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、点击预约的
    mp = MyPage(driver)
    mp.click_reservation_page()
    yield driver


@pytest.fixture(scope='class')
def to_cloud_onhook_page(driver):
    """
    进入到云挂机卡片页
    :param driver:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、点击云挂机
    mp = MyPage(driver)
    mp.click_cloud_onhook()
    yield driver


@pytest.fixture(scope='class')
def to_fastplay_page(driver):
    """
    进入到快玩卡片页
    :param driver:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、点击双开
    mp = MyPage(driver)
    mp.click_double_open()
    yield driver


@pytest.fixture(scope='class')
def to_monthcard_page2(driver):
    """
    首页进入到月卡页面
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、进入月卡页面
    gp = GamePage(driver)
    gp.enter_monthcard_page()
    yield driver


@pytest.fixture(scope='class')
def to_search_page(driver):
    """
    首页搜索游戏
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、搜索游戏
    gp = GamePage(driver)
    gp.enter_search_page(**eval(G_data[0]['request_data']))
    yield driver


@pytest.fixture(scope='class')
def search_to_live_page(driver):
    """
    首页搜索进入直播
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、搜索游戏
    gp = GamePage(driver)
    gp.enter_search_page(**eval(G_data[3]['request_data']))
    yield driver


@pytest.fixture(scope='class')
def to_game_details_page(driver):
    """
    游戏详情页
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、搜索游戏
    gp = GamePage(driver)
    gp.enter_search_page(**eval(G_data[0]['request_data']))
    # 3、进入游戏详情页
    gp.enter_details_page()
    yield driver


@pytest.fixture(scope='class')
def details_page_to_live(driver):
    """
    游戏详情页进入直播
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、搜索游戏
    gp = GamePage(driver)
    gp.enter_search_page(**eval(G_data[3]['request_data']))
    # 3、进入游戏详情页
    gp.enter_details_page()
    yield driver


@pytest.fixture(scope='class')
def to_cloudgame_page(driver):
    """
    进入到云玩页面
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、搜索游戏
    gp = GamePage(driver)
    gp.enter_search_page(**eval(G_data[0]['request_data']))
    # 3、进入游戏详情页
    gp.enter_details_page()
    # 4、点击云玩
    gp.click_cloudgame()
    yield driver


@pytest.fixture(scope='class')
def to_community_page(driver):
    """
    进入到社区页面
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、搜索游戏
    gp = GamePage(driver)
    gp.enter_search_page(**eval(G_data[1]['request_data']))
    # 3、进入游戏详情页
    gp.enter_details_page()
    # 4、点击社区
    gp.enter_community_page()
    yield driver


@pytest.fixture(scope='class')
def to_live_list(driver):
    """
    首页直播分栏
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、点击直播分栏
    gp = GamePage(driver)
    gp.click_live_column()
    yield driver


@pytest.fixture(scope='class')
def to_first_launch_page(driver):
    """
    点击今日首发
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、点击今日首发
    gp = GamePage(driver)
    gp.enter_firstlaunch_page()
    yield driver


@pytest.fixture(scope='class')
def to_signin_page(driver):
    """
    首页签到页面
    :param driver:
    :return:
    """
    # 1、校验登录
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    mp = MyPage(driver)
    a = mp.is_login()
    lp = LoginPage(driver)
    if a:
        mp.enter_login_page()
        lp.login(**settings.TEST_USER)
        lp.delay(2)
    else:
        pass
    # 2、进入首页
    np.switch_navigation('游戏')
    # 3、点击签到
    gp = GamePage(driver)
    gp.enter_signin_page()
    yield driver


@pytest.fixture(scope='class')
def to_signin_page2(driver):
    """
    切换账号进入签到页面
    :param driver:
    :return:
    """
    # 1、校验登录
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    mp = MyPage(driver)
    a = mp.is_login()
    lp = LoginPage(driver)
    sp = SettingsPage(driver)
    if not a:
        mp.enter_settings_page()
        sp.logout()
        mp.enter_login_page()
        lp.login(**settings.TEST_USER2)
    else:
        pass
    # 2、进入首页
    np.switch_navigation('游戏')
    # 3、点击签到
    gp = GamePage(driver)
    gp.enter_signin_page()
    yield driver


@pytest.fixture(scope='class')
def to_group_page(driver):
    """
    进入群聊列表
    :param driver:
    :return:
    """
    # 1、点击群聊列表
    np = NavigationPage(driver)
    np.switch_navigation('群聊')
    # 2、进入群聊内页
    GroupPage(driver)
    yield driver


@pytest.fixture(scope='class')
def to_emption_page(driver):
    """
    进入交易购买页面
    :param driver:
    :return:
    """
    # 1、进入回收页面
    np = NavigationPage(driver)
    np.switch_navigation('回收')
    # 2、点击购买
    rp = RecoveryPage(driver)
    rp.enter_roles_details(**eval(G_data[1]['request_data']))
    yield driver


@pytest.fixture(scope='class')
def to_role_details_page(driver):
    """
    进入角色详情页
    :param driver:
    :return:
    """
    # 1、进入回收页面
    np = NavigationPage(driver)
    np.switch_navigation('回收')
    # 2、进入角色详情页
    rp = RecoveryPage(driver)
    rp.enter_roles_details(**eval(G_data[1]['request_data']))
    yield driver


@pytest.fixture(scope='class')
def to_init_account_list_page(driver):
    """
    进入开局号列表页
    :param driver:
    :return:
    """
    # 1、进入回收页面
    np = NavigationPage(driver)
    np.switch_navigation('回收')
    # 2、进入开局号列表页
    rp = RecoveryPage(driver)
    rp.enter_init_account_list()
    # 3、关闭开局号列表页弹窗
    rp.close_init_account_popup()
    # 4、关闭开局号列表toast
    rp.close_init_account_toast()
    yield driver


@pytest.fixture(scope='class')
def to_init_account_details_page(driver):
    """
    进入开局号详情页
    :param driver:
    :return:
    """
    # 1、进入回收页面
    np = NavigationPage(driver)
    np.switch_navigation('回收')
    # 2、进入开局号列表页
    rp = RecoveryPage(driver)
    rp.enter_init_account_list()
    # 3、关闭开局号列表页弹窗
    rp.close_init_account_popup()
    # 4、关闭开局号列表toast
    rp.close_init_account_toast()
    # 5、进入开局号详情页
    rp.enter_init_account_details()
    yield driver


# if __name__ == '__main__':
#     for Gamedata in G_data:
#         print(G_data[1]['request_data'])
#         print(Gamedata)
#         break

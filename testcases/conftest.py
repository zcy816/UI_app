# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/15 16:10
# Author:xiaobin
# File:conftest.py
# Software:PyCharm

import pytest
import allure
import settings
from appium import webdriver
from page_objects.navigation_page import NavigationPage
from page_objects.login_page import LoginPage
from page_objects.My_page import MyPage
from page_objects.Game_page import GamePage
from page_objects.Recovery_page import RecoveryPage
from page_objects.IM_page import IMPage
from page_objects.personal_page import PersonalPage
from common.excel_handler import ExcelHandle

init_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'init_account_data')
G_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'game_search_data')
cloud_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'cloud_game_search_data')
C_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'community_search_data')
role_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'role_search_data')
IM_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'im_name_data')


@pytest.fixture(scope='class')
def driver():
    """
    打开APP
    :return:
    """
    with webdriver.Remote(
            settings.APPIUM_SERVER_HOST,
            desired_capabilities=settings.DESIRED_CAPS) as session:
        lg = LoginPage(session)
        lg.app_policy()
        lg.system_allow_permission()
        lg.popup_ad()
        lg.click_remind_text()
        yield session


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # 执行所有其他钩子以获取 Report对象
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        # 获取 driver fixture
        driver = item.funcargs.get('driver')
        if driver:
            # 捕获并附加截图
            screenshot = driver.get_screenshot_as_png()
            allure.attach(screenshot, name="异常截图", attachment_type=allure.attachment_type.PNG)


@pytest.fixture(scope='class')
def to_home_page(driver):
    """
    进入首页
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    np.delay(3)
    yield driver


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
    lg.phone_login(**settings.TEST_PHONE)
    yield driver


@pytest.fixture(scope='class')
def to_logout_page(driver):
    # 1、进入我的页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    mp = MyPage(driver)
    a = mp.is_login()
    lg = LoginPage(driver)
    if a:
        mp.enter_login_page()
        lg.user_login(**settings.TEST_USER)
        lg.delay(2)
    # 2、进入登录页面
    yield driver


@pytest.fixture(scope='function')
def to_my_page(driver):
    """
    进入到我的页面
    :param driver:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    yield driver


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
def to_personal_page(driver):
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
    mp.enter_personal_page()
    yield driver


@pytest.fixture(scope='class')
def to_community_page(driver):
    """
    个人中心进入游戏社区页
    :param driver:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入游戏社区页
    mp = MyPage(driver)
    mp.enter_personal_page()
    pp = PersonalPage(driver)
    pp.enter_community_page(**eval(C_data[0]['request_data']))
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
def to_vouchers_page2(driver):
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
    mp.enter_vouchers_page2()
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
def to_month_card_page(driver):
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
    mp.enter_month_card_page()
    yield driver


@pytest.fixture(scope='class')
def to_month_card_payment(driver):
    """
    进入到月卡支付页面
    :param driver:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入月卡支付页面
    mp = MyPage(driver)
    mp.enter_month_card_payment()
    yield driver


@pytest.fixture(scope='class')
def to_invite_page(driver):
    """
    进入到邀请有奖页面
    :param driver:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入月卡支付页面
    mp = MyPage(driver)
    mp.enter_invite_page()
    yield driver


@pytest.fixture(scope='class')
def to_played_page(driver):
    """
    进入我玩过的
    :param driver:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、点击我玩过的
    mp = MyPage(driver)
    mp.enter_played_page()
    yield driver


@pytest.fixture(scope='class')
def to_reserve_page(driver):
    """
    进入预约的
    :param driver:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、点击我玩过的
    mp = MyPage(driver)
    mp.enter_reserve_page()
    mp.delay(2)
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
    # 2、进入云挂机卡片页面
    mp = MyPage(driver)
    mp.enter_cloud_onhook_page()
    mp.delay(1)
    yield driver


@pytest.fixture(scope='class')
def to_cloud_onhook_payment(driver):
    """
    进入到云挂机购买页面
    :param driver:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入云挂机支付页面
    mp = MyPage(driver)
    mp.enter_cloud_onhook_payment()
    yield driver


@pytest.fixture(scope='function')
def to_fast_play_page(driver):
    """
    进入到快玩卡片页
    :param driver:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入快玩卡片页面
    mp = MyPage(driver)
    mp.enter_fast_play_page()
    yield driver


@pytest.fixture(scope='class')
def to_reserve_page2(driver):
    """
    首页预约分栏
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    np.delay(3)
    # 2、点击预约分栏
    gp = GamePage(driver)
    gp.click_reserve_column()
    gp.delay(2)
    yield driver


@pytest.fixture(scope='class')
def to_live_column(driver):
    """
    进入弹幕游戏分栏
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    np.delay(3)
    # 2、点击弹幕游戏分栏
    gp = GamePage(driver)
    gp.enter_live_column()
    gp.delay(1)
    yield driver


@pytest.fixture(scope='class')
def to_live_page(driver):
    """
    首页进入弹幕游戏
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    np.delay(3)
    # 2、点击弹幕游戏分栏
    gp = GamePage(driver)
    gp.enter_live_column()
    gp.delay(1)
    # 3、进入弹幕游戏
    gp.enter_live_page()
    gp.delay(2)
    yield driver


@pytest.fixture(scope='class')
def to_game_details_page(driver):
    """
    进入游戏详情页
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    np.delay(3)
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval(G_data[0]['request_data']))
    yield driver


@pytest.fixture(scope='class')
def to_community_page2(driver):
    """
    进入游戏社区页
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    np.delay(3)
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval(C_data[0]['request_data']))
    # 4、进入游戏社区页
    gp.enter_community_page()
    yield driver


@pytest.fixture(scope='class')
def to_game_share_page(driver):
    """
    进入游戏详情页分享
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    np.delay(3)
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval(G_data[0]['request_data']))
    # 3、进入分享界面
    gp.enter_game_share()
    yield driver


@pytest.fixture(scope='class')
def to_cloud_game_page(driver):
    """
    进入到云玩页面
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    np.delay(3)
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval(cloud_data[0]['request_data']))
    # 3、点击云玩
    gp.click_cloud_game()
    yield driver


@pytest.fixture(scope='class')
def to_sign_page(driver):
    """
    首页签到页面
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    np.delay(3)
    # 2、点击签到
    gp = GamePage(driver)
    gp.enter_sign_page()
    yield driver


@pytest.fixture(scope='class')
def to_im_page(driver):
    """
    进入指定群聊
    :param driver:
    :return:
    """
    # 1、点击群聊列表
    np = NavigationPage(driver)
    np.switch_navigation('群聊')
    # 2、进入指定群聊
    im = IMPage(driver)
    im.enter_im_page(**eval(IM_data[0]['request_data']))
    im.delay(3)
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
    np.delay(2)
    # 2、进入角色详情页
    rp = RecoveryPage(driver)
    rp.enter_role_details(**eval(role_data[0]['request_data']))
    rp.delay(3)
    yield driver


@pytest.fixture(scope='class')
def to_role_share_page(driver):
    """
    进入角色详情页分享
    :param driver:
    :return:
    """
    # 1、进入回收页面
    np = NavigationPage(driver)
    np.switch_navigation('回收')
    np.delay(2)
    # 2、进入角色详情页
    rp = RecoveryPage(driver)
    rp.enter_role_details(**eval(role_data[0]['request_data']))
    # 2、进入分享界面
    rp.enter_role_share()
    yield driver


@pytest.fixture(scope='class')
def to_role_payment(driver):
    """
    进入角色购买页
    :param driver:
    :return:
    """
    # 1、进入回收页面
    np = NavigationPage(driver)
    np.switch_navigation('回收')
    np.delay(2)
    # 2、进入角色详情页
    rp = RecoveryPage(driver)
    rp.enter_role_details(**eval(role_data[0]['request_data']))
    # 2、进入角色购买界面
    rp.enter_role_payment()
    yield driver


@pytest.fixture(scope='class')
def to_init_page(driver):
    """
    游戏详情页进入开局号列表页
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    np.delay(3)
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval(init_data[0]['request_data']))
    # 3、进入开局号列表页
    gp.click_init_account()
    gp.delay(1)
    yield driver


@pytest.fixture(scope='class')
def to_init_details(driver):
    """
    进入开局号详情页
    :param driver:
    :return:
    """
    # 1、进入回收页面
    np = NavigationPage(driver)
    np.switch_navigation('回收')
    np.delay(2)
    # 2、进入开局号列表页
    rp = RecoveryPage(driver)
    rp.enter_init_account_list(**eval(init_data[0]['request_data']))
    # 3、进入开局号详情页
    rp.select_district_and_role('Q247', '龙姬')
    rp.enter_init_account_details()
    yield driver


@pytest.fixture(scope='class')
def to_init_remind_page(driver):
    """
    进入开局号上架提醒页面
    :param driver:
    :return:
    """
    # 1、进入回收页面
    np = NavigationPage(driver)
    np.switch_navigation('回收')
    np.delay(2)
    # 2、进入开局号列表页
    rp = RecoveryPage(driver)
    rp.enter_init_account_list(**eval(init_data[0]['request_data']))
    # 3、进入开局号上架提醒页面
    rp.select_district_and_role('Q247', '龙姬')
    rp.enter_init_account_remind()
    yield driver


@pytest.fixture(scope='class')
def to_init_payment(driver):
    """
    进入开局号支付页
    :param driver:
    :return:
    """
    # 1、进入回收页面
    np = NavigationPage(driver)
    np.switch_navigation('回收')
    np.delay(2)
    # 2、进入开局号详情页
    rp = RecoveryPage(driver)
    rp.enter_init_account_list(**eval(init_data[0]['request_data']))
    rp.select_district_and_role('Q247', '龙姬')
    rp.enter_init_account_payment()
    yield driver

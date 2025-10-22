# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/15 16:10
# Author:Test-hejunrong
# File:conftest.py
# Software:PyCharm

import pytest
import allure
import sys
import os
# 将项目根目录添加到 sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import settings
from appium import webdriver
from page_objects.navigation_page import NavigationPage
from page_objects.cloud_page import CloudPage
from page_objects.My_page import MyPage
from page_objects.Game_page import GamePage
from page_objects.Trade_page import TradePage
from page_objects.IM_page import IMPage
from page_objects.personal_page import PersonalPage
from page_objects.settings_page import SettingsPage
from common.excel_handler import ExcelHandle

# 读取游戏名称数据
G_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'game_name_data')

@pytest.fixture(scope='class')
def driver(request):
    """
    打开APP
    :return:
    """
    appium_server_host = request.config.getoption("--appium-server-host")
    with webdriver.Remote(
            appium_server_host,
            desired_capabilities=settings.DESIRED_CAPS) as session:
        # gp = GamePage(session)
        # gp.agree_popup_policy()
        # gp.system_allow_permission()
        # gp.close_popup_ad()
        # gp.click_remind_text()
        cp = CloudPage(session)
        cp.close_idle_cloud()
        yield session

def pytest_addoption(parser):
    """
    添加自定义命令行参数
    """
    parser.addoption(
        "--appium-server-host", action="store", default="http://127.0.0.1:4723/wd/hub",
        help="Appium server host URL"
    )

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # 执行所有其他钩子以获取 Report 对象
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        # 获取 driver fixture
        driver = item.funcargs.get('driver')
        if driver:
            # 捕获并附加截图
            try:
                screenshot = driver.get_screenshot_as_png()
                allure.attach(screenshot, name="异常截图", attachment_type=allure.attachment_type.PNG)
            except Exception as e:
                allure.attach(str(e), name="截图失败原因", attachment_type=allure.attachment_type.TEXT)
                print(f"截取屏幕截图失败: {e}")
            # 日志安全写入
        logger = getattr(item, 'logger', None)
        if logger:
            try:
                logger.info(f"{item.name} 测试失败，已处理截图和异常信息")
            except Exception as log_e:
                print(f"日志写入失败: {log_e}")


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
    sp = SettingsPage(driver)
    a = mp.is_login()
    # 3、退出登录状态
    if a is False:
        mp.enter_settings_drawer()
        sp.logout()
    mp.enter_login_page()
    yield driver

@pytest.fixture(scope='class')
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
def to_authentication_page(driver):
    """
    进入到实名认证页面
    :param driver:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入设置抽屉页面
    mp = MyPage(driver)
    mp.enter_settings_drawer()
    # 3、进入实名认证页面
    sp = SettingsPage(driver)
    sp.entet_authentication()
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
    进入游戏社区页
    :param driver:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、 进入个人主页
    mp = MyPage(driver)
    mp.enter_personal_page()
    # 3、进入游戏社区页
    pp = PersonalPage(driver)
    pp.enter_community_page(**eval([row for row in G_data if row.get('title') == '玩家圈子'][0]['request_data']))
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
    mp.enter_voucher_page()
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
def to_cloud_onhook_page(driver):
    """
    进入到云挂机卡片页
    :param driver:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver)
    np.switch_navigation('我的')
    # 2、进入我玩过的页面
    mp = MyPage(driver)
    mp.enter_played_page()
    # 3、进入云挂机卡片页面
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
    # 2、进入我玩过的页面
    mp = MyPage(driver)
    mp.enter_played_page()
    # 3、进入云挂机支付页面
    mp.enter_cloud_onhook_payment()
    mp.delay(1)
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
    # 2、进入预约分栏
    gp = GamePage(driver)
    gp.enter_reserve_list()
    gp.delay(1)
    yield driver

@pytest.fixture(scope='class')
def to_live_page(driver):
    """
    详情页进入直播
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、进入直播间
    gp = GamePage(driver)
    gp.enter_live_page()
    yield driver

@pytest.fixture(scope='class')
def to_cloud_details_page(driver):
    """
    进入云游戏详情页
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、进入云游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '云游戏'][0]['request_data']))
    yield driver

@pytest.fixture(scope='class')
def to_h5_game_page(driver):
    """
    进入h5游戏详情页
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、进入h5游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == 'h5游戏'][0]['request_data']))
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
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '云挂机/游戏搜索'][0]['request_data']))
    yield driver

@pytest.fixture(scope='class')
def to_game_info_page(driver):
    """
    进入游戏信息页
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '游戏信息'][0]['request_data']))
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
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '玩家圈子'][0]['request_data']))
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
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '云挂机/游戏搜索'][0]['request_data']))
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
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '云游戏'][0]['request_data']))
    # 3、进入云玩
    gp.enter_cloud_game()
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
    # 1、进入群聊列表
    np = NavigationPage(driver)
    np.switch_navigation('群聊')
    # 2、进入指定群聊
    im = IMPage(driver)
    im.enter_im_page('auto')
    im.delay(2)
    yield driver

@pytest.fixture(scope='class')
def to_trade_page(driver):
    """
    进入交易页面
    :param driver:
    :return:
    """
    # 1、进入交易页面
    np = NavigationPage(driver)
    np.switch_navigation('交易')
    # 2、搜索指定游戏
    tp = TradePage(driver)
    tp.enter_buy_page()
    tp.search_role_buy(**eval([row for row in G_data if row.get('title') == '开局号/放心玩'][0]['request_data']))
    yield driver

@pytest.fixture(scope='class')
def to_role_details_page(driver):
    """
    进入角色详情页
    :param driver:
    :return:
    """
    # 1、进入交易页面
    np = NavigationPage(driver)
    np.switch_navigation('交易')
    # 2、进入角色详情页
    tp = TradePage(driver)
    tp.enter_buy_page()
    tp.search_role_buy(**eval([row for row in G_data if row.get('title') == '开局号/放心玩'][0]['request_data']))
    tp.enter_role_details()
    tp.delay(1)
    yield driver

@pytest.fixture(scope='class')
def to_role_share_page(driver):
    """
    进入角色分享页面
    :param driver:
    :return:
    """
    # 1、进入交易页面
    np = NavigationPage(driver)
    np.switch_navigation('交易')
    # 2、进入角色详情页
    tp = TradePage(driver)
    tp.enter_buy_page()
    tp.search_role_buy(**eval([row for row in G_data if row.get('title') == '开局号/放心玩'][0]['request_data']))
    tp.enter_role_details()
    # 2、进入分享界面
    tp.share_role()
    yield driver

@pytest.fixture(scope='class')
def to_init_page(driver):
    """
    进入开局号列表页
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '开局号/放心玩'][0]['request_data']))
    # 3、进入开局号列表页
    gp.enter_init_account()
    gp.delay(1)
    yield driver

@pytest.fixture(scope='class')
def to_free_play_page(driver):
    """
    进入放心玩页面
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、进入游戏详情页
    gp = GamePage(driver)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '开局号/放心玩'][0]['request_data']))
    # 3、进入放心玩页面
    gp.enter_free_to_play()
    gp.delay(1)
    yield driver

# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/15 16:10
# Author:Test-hejunrong
# File:conftest.py
# Software:PyCharm

import os
import sys
import pytest
import allure
import settings
# 将项目根目录添加到 sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from appium import webdriver
from manage_server import ManageDevices
from common.excel_handler import ExcelHandle
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from page_objects.Game_page import GamePage
from page_objects.cloud_page import CloudPage
from page_objects.Trade_page import TradePage
from page_objects.IM_page import IMPage
from page_objects.My_page import MyPage
from page_objects.personal_page import PersonalPage
from page_objects.settings_page import SettingsPage

# 读取游戏名称数据
G_data = ExcelHandle().read_data(settings.TEST_DATA_FILE, 'game_name_data')

def pytest_addoption(parser):
    """
    添加命令行参数
    :param parser:
    :return:
    """
    parser.addoption(
        "--appium-server-host", action="store", default="http://127.0.0.1:4723/wd/hub",
        help="Appium服务地址"
    )
    parser.addoption(
        "--udid", action="store", default=None,
        help="设备udid"
    )

def pytest_collection_modifyitems(config, items):
    """
    根据设备状态动态跳过测试用例
    1、无手机卡跳过一键登录、验证码登录测试用例
    2、鸿蒙系统跳过支付、下载安装测试用例
    :param config:
    :param items:
    :return:
    """
    udid = config.getoption("--udid")
    sim_state = AppBasePage.get_sim_state(udid)
    phone_brand = AppBasePage.get_phone_brand(udid)
    for item in items:
        parent_name = str(item.parent)
        # 手机卡判断
        if "TestOneClickLogin" in parent_name or "TestCodeLogin" in parent_name:
            if sim_state != "loaded":
                item.add_marker(pytest.mark.skip(reason="设备无手机卡"))
        # 品牌判断
        if "TestPayment" in parent_name or "TestDownloadInstall" in parent_name:
            if phone_brand == "huawei":
                item.add_marker(pytest.mark.skip(reason="不支持鸿蒙系统"))

@pytest.fixture(scope='class')
def udid(request):
    """
    获取设备udid
    :param request:
    :return:
    """
    return request.config.getoption("--udid")

@pytest.fixture(scope='class')
def driver(request, udid):
    """
    打开APP
    :return:
    """
    appium_server_host = request.config.getoption("--appium-server-host")
    desired_caps = ManageDevices().get_desired_caps(udid)
    print(f"即将连接 Appium Server Host: {appium_server_host}")
    print(f"即将使用 Desired Capabilities: {desired_caps}")
    with webdriver.Remote(
            appium_server_host,
            desired_capabilities=desired_caps) as session:
        cp = CloudPage(session, udid)
        cp.system_allow_permission()
        # cp.click_remind_text()
        # cp.close_idle_cloud()
        yield session

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    钩子函数
    1、测试用例失败时，截取屏幕截图并附加到Allure报告中
    2、日志安全写入，防止日志写入失败导致测试中断
    :param item:
    :param call:
    :return:
    """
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
def to_home_page(driver, udid):
    """
    进入首页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    yield driver

@pytest.fixture(scope='class')
def to_login_page(driver, udid):
    """
    进入到登录页面
    :param driver:
    :param udid:
    :return:
    """
    
    # 1、进入我的页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入登录页面
    mp = MyPage(driver, udid)
    sp = SettingsPage(driver, udid)
    a = mp.is_login()
    # 3、退出登录状态
    if a is False:
        mp.enter_settings_drawer()
        sp.logout()
    mp.enter_login_page()
    yield driver

@pytest.fixture(scope='class')
def to_my_page(driver, udid):
    """
    进入到我的页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    yield driver

@pytest.fixture(scope='class')
def to_download_page(driver, udid):
    """
    进入到游戏下载页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入游戏下载页面
    mp = MyPage(driver, udid)
    mp.enter_download_page()
    yield driver

@pytest.fixture(scope='class')
def to_settings_page(driver, udid):
    """
    进入到设置页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入设置页面
    mp = MyPage(driver, udid)
    mp.enter_settings_page()
    yield driver

@pytest.fixture(scope='class')
def to_authentication_page(driver, udid):
    """
    进入到实名认证页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入设置抽屉页面
    mp = MyPage(driver, udid)
    mp.enter_settings_drawer()
    # 3、进入实名认证页面
    sp = SettingsPage(driver, udid)
    sp.entet_authentication()
    yield driver

@pytest.fixture(scope='class')
def to_message_page(driver, udid):
    """
    进入到消息列表
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入消息列表
    mp = MyPage(driver, udid)
    mp.enter_message_page()
    yield driver

@pytest.fixture(scope='class')
def to_personal_page(driver, udid):
    """
    进入个人主页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入个人主页
    mp = MyPage(driver, udid)
    mp.enter_personal_page()
    yield driver

@pytest.fixture(scope='class')
def to_community_page(driver, udid):
    """
    进入游戏社区页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、 进入个人主页
    mp = MyPage(driver, udid)
    mp.enter_personal_page()
    # 3、进入游戏社区页
    pp = PersonalPage(driver, udid)
    pp.enter_community_page(**eval([row for row in G_data if row.get('title') == '玩家圈子'][0]['request_data']))
    yield driver

@pytest.fixture(scope='class')
def to_vouchers_page(driver, udid):
    """
    个人中心进入代金券页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入代金券页面
    mp = MyPage(driver, udid)
    mp.enter_voucher_page()
    yield driver

@pytest.fixture(scope='class')
def to_vouchers_page2(driver, udid):
    """
    月卡进入代金券页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入代金券页面
    mp = MyPage(driver, udid)
    mp.enter_vouchers_page2()
    yield driver

@pytest.fixture(scope='class')
def to_recharge_page(driver, udid):
    """
    进入余额充值页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入余额充值页面
    mp = MyPage(driver, udid)
    mp.enter_recharge_page()
    yield driver

@pytest.fixture(scope='class')
def to_month_card_page(driver, udid):
    """
    个人中心进入到月卡页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入月卡页面
    mp = MyPage(driver, udid)
    mp.enter_month_card_page()
    yield driver

@pytest.fixture(scope='class')
def to_month_card_payment(driver, udid):
    """
    进入到月卡支付页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入我的页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入月卡支付页面
    mp = MyPage(driver, udid)
    mp.enter_month_card_payment()
    yield driver

@pytest.fixture(scope='class')
def to_played_page(driver, udid):
    """
    进入我玩过的
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、点击我玩过的
    mp = MyPage(driver, udid)
    mp.enter_played_page()
    yield driver

@pytest.fixture(scope='class')
def to_cloud_onhook_page(driver, udid):
    """
    进入到云挂机卡片页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入我玩过的页面
    mp = MyPage(driver, udid)
    mp.enter_played_page()
    # 3、进入云挂机卡片页面
    mp.enter_cloud_onhook_page()
    mp.delay(1)
    yield driver

@pytest.fixture(scope='class')
def to_cloud_onhook_payment(driver, udid):
    """
    进入到云挂机购买页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入个人中心
    np = NavigationPage(driver, udid)
    np.switch_navigation('我的')
    # 2、进入我玩过的页面
    mp = MyPage(driver, udid)
    mp.enter_played_page()
    # 3、进入云挂机支付页面
    mp.enter_cloud_onhook_payment()
    mp.delay(1)
    yield driver

@pytest.fixture(scope='class')
def to_reserve_page2(driver, udid):
    """
    首页预约分栏
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入预约分栏
    gp = GamePage(driver, udid)
    gp.enter_reserve_list()
    gp.delay(1)
    yield driver

@pytest.fixture(scope='class')
def to_live_page(driver, udid):
    """
    详情页进入直播
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入直播间
    gp = GamePage(driver, udid)
    gp.enter_live_page()
    yield driver

@pytest.fixture(scope='class')
def to_cloud_details_page(driver, udid):
    """
    进入云游戏详情页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入云游戏详情页
    gp = GamePage(driver, udid)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '云游戏'][0]['request_data']))
    yield driver

@pytest.fixture(scope='class')
def to_h5_game_page(driver, udid):
    """
    进入h5游戏详情页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入h5游戏详情页
    gp = GamePage(driver, udid)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == 'h5游戏'][0]['request_data']))
    yield driver

@pytest.fixture(scope='class')
def to_game_details_page(driver, udid):
    """
    进入游戏详情页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入游戏详情页
    gp = GamePage(driver, udid)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '云挂机/游戏搜索'][0]['request_data']))
    yield driver

@pytest.fixture(scope='class')
def to_game_info_page(driver, udid):
    """
    进入游戏信息页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入游戏详情页
    gp = GamePage(driver, udid)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '游戏信息'][0]['request_data']))
    yield driver

@pytest.fixture(scope='class')
def to_community_page2(driver, udid):
    """
    进入游戏社区页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入游戏详情页
    gp = GamePage(driver, udid)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '玩家圈子'][0]['request_data']))
    # 4、进入游戏社区页
    gp.enter_community_page()
    yield driver

@pytest.fixture(scope='class')
def to_game_share_page(driver, udid):
    """
    进入游戏详情页分享
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入游戏详情页
    gp = GamePage(driver, udid)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '云挂机/游戏搜索'][0]['request_data']))
    # 3、进入分享界面
    gp.enter_game_share()
    yield driver

@pytest.fixture(scope='class')
def to_cloud_game_page(driver, udid):
    """
    进入到云玩页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入游戏详情页
    gp = GamePage(driver, udid)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '云游戏'][0]['request_data']))
    # 3、进入云玩
    gp.enter_cloud_game()
    yield driver

@pytest.fixture(scope='class')
def to_sign_page(driver, udid):
    """
    首页签到页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、点击签到
    gp = GamePage(driver, udid)
    gp.enter_sign_page()
    yield driver

@pytest.fixture(scope='class')
def to_im_page(driver, udid):
    """
    进入指定群聊
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入群聊列表
    np = NavigationPage(driver, udid)
    np.switch_navigation('群聊')
    # 2、进入指定群聊
    im = IMPage(driver, udid)
    im.enter_im_page('auto')
    im.delay(2)
    yield driver

@pytest.fixture(scope='class')
def to_trade_page(driver, udid):
    """
    进入交易页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入交易页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('交易')
    # 2、搜索指定游戏
    tp = TradePage(driver, udid)
    tp.enter_buy_page()
    tp.search_role_buy(**eval([row for row in G_data if row.get('title') == '角色搜索'][0]['request_data']))
    yield driver

@pytest.fixture(scope='class')
def to_role_details_page(driver, udid):
    """
    进入角色详情页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入交易页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('交易')
    # 2、进入角色详情页
    tp = TradePage(driver, udid)
    tp.enter_buy_page()
    tp.search_role_buy(**eval([row for row in G_data if row.get('title') == '角色搜索'][0]['request_data']))
    tp.enter_role_details()
    tp.delay(1)
    yield driver

@pytest.fixture(scope='class')
def to_role_share_page(driver, udid):
    """
    进入角色分享页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入交易页面
    np = NavigationPage(driver, udid)
    np.switch_navigation('交易')
    # 2、进入角色详情页
    tp = TradePage(driver, udid)
    tp.enter_buy_page()
    tp.search_role_buy(**eval([row for row in G_data if row.get('title') == '角色搜索'][0]['request_data']))
    tp.enter_role_details()
    # 2、进入分享界面
    tp.share_role()
    yield driver

@pytest.fixture(scope='class')
def to_init_page(driver, udid):
    """
    进入开局号列表页
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入游戏详情页
    gp = GamePage(driver, udid)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '开局号/放心玩'][0]['request_data']))
    # 3、进入开局号列表页
    gp.enter_init_account()
    gp.delay(1)
    yield driver

@pytest.fixture(scope='class')
def to_free_play_page(driver, udid):
    """
    进入放心玩页面
    :param driver:
    :param udid:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver, udid)
    np.switch_navigation('游戏')
    # 2、进入游戏详情页
    gp = GamePage(driver, udid)
    gp.enter_details_page(**eval([row for row in G_data if row.get('title') == '开局号/放心玩'][0]['request_data']))
    # 3、进入放心玩页面
    gp.enter_free_to_play()
    gp.delay(1)
    yield driver

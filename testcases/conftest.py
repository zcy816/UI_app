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
from page_objects.my_page import MyPage
from page_objects.settings_page import SettingsPage
from page_objects.game_page import GamePage
from page_objects.recovery_page import RecoveryPage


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
def to_service_page(driver):
    """
    进入到联系客服页面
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
def to_search_page(driver):
    """
    进入到搜索页面
    :param driver:
    :return:
    """
    # 1、进入首页
    np = NavigationPage(driver)
    np.switch_navigation('游戏')
    # 2、搜索游戏
    gp = GamePage(driver)
    gp.enter_searchgame_page()
    yield driver

@pytest.fixture(scope='class')
def to_firstlaunch_page(driver):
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
    进入签到页面
    :param driver:
    :return:
    """
    # 1、校验登录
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
    # 2、进入首页
    np.switch_navigation('游戏')
    # 3、点击签到
    gp = GamePage(driver)
    gp.enter_signin_page()
    yield driver

@pytest.fixture(scope='class')
def to_signin_page2(driver):
    """
    进入签到页面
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
    if a == False:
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
def to_emption_page(driver):
    """
    进入回收购买页面
    :param driver:
    :return:
    """
    # 1、进入回收页面
    np = NavigationPage(driver)
    np.switch_navigation('回收')
    # 2、点击购买
    rp = RecoveryPage(driver)
    rp.enter_emption_page()
    yield driver


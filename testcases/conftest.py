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
from page_objects.monthcard_page import MonthCardPage
from page_objects.service_page import ServicePage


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
def login_driver(to_login_page):
        # 1、登录
        lp = LoginPage(to_login_page)
        lp.login(**settings.TEST_USER)
        # 2、延迟两秒等待登录
        lp.delay(2)
        yield to_login_page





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
    进入到月卡页面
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







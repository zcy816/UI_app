# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: share_page.py
# @Author:hejunrong
# @Time : 2023/11/22 15:30

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class SharePage(AppBasePage, BaseCase):
    name = '分享功能'


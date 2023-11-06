# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: award_page.py
# @Author:hejunrong
# @Time : 2023/10/30 10:20

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class AwardPage(AppBasePage, BaseCase):
    name = '有奖任务'


    # 我知道了
    know_btn_loc = (MobileBy.XPATH, '//*[@text="我知道了"]')

    # 报名任务按钮
    register_task = (MobileBy.XPATH,'//android.widget.ListView/android.widget.LinearLayout[1]/android.widget.RelativeLayout/android.widget.LinearLayout/android.widget.RelativeLayout/android.widget.TextView')

    # 报名提示弹窗-确定按钮
    confirm_btn_loc = (MobileBy.XPATH, '//*[@text="确定"]')


    def trial(self):
        """
        试玩有奖
        :return:
        """
        if self.wait(MobileBy.XPATH,'//*[@text="云游戏温馨提醒"]'):
            self.wait_element_is_visible(self.know_btn_loc,'我知道了').click()
        else:
            pass
        try:
            if self.wait(MobileBy.ID,'com.smwl.x7market:id/task_center_pic_iv'):
                self.logger.info('试玩有奖页面正常')
            else:
                self.get_page_screenshot()
                self.logger.error('试玩有奖页面异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def register(self):
        """
        报名任务
        :return:
        """
        self.wait_element_is_visible(self.register_task, '报名任务').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/dialog_red_hint_tv'):
            self.wait_element_is_visible(self.confirm_btn_loc,'点击确定').click()
            self.logger.info('报名成功')
        else:
            self.get_page_screenshot()
            self.logger.info('报名失败')


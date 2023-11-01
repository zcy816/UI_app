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

    # 试玩有奖按钮
    trial_award = (MobileBy.XPATH,'//*[@text="试玩有奖"]')

    # 邀请有奖按钮
    invite_award = (MobileBy.XPATH,'//*[@text="邀请有奖"]')

    # 绑定微信有奖按钮
    bind_award = (MobileBy.XPATH,'//*[@text="绑定微信有奖"]')

    # 我知道了
    know_loc = (MobileBy.XPATH, '//*[@text="我知道了"]')

    # 报名任务按钮
    register_task = (MobileBy.XPATH,'//android.widget.ListView/android.widget.LinearLayout[1]/android.widget.RelativeLayout/android.widget.LinearLayout/android.widget.RelativeLayout/android.widget.TextView')

    # 报名提示弹窗-确定按钮
    confirm_btn_loc = (MobileBy.XPATH, '//*[@text="确定"]')

    # 立即认证
    authenticate_btn_loc = (MobileBy.XPATH, '//*[@text="立即认证"]')
    # 真实姓名
    realname_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[1]')
    # 身份证号码
    idcard_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[2]')
    # 确认提交按钮
    submission_btn_loc = (MobileBy.XPATH, '//*[@text="确认提交"]')
    # 认证成功title
    authentication_success = (MobileBy.XPATH, '//*[@text="恭喜你，验证成功"]')


    def trial(self):
        """
        试玩有奖
        :return:
        """
        self.wait_element_is_visible(self.trial_award,'试玩有奖').click()
        if self.wait(MobileBy.XPATH,'//*[@text="云游戏温馨提醒"]'):
            self.wait_element_is_visible(self.know_loc,'我知道了').click()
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


    def invite(self):
        """
        邀请有奖
        :return:
        """
        self.wait_element_is_visible(self.invite_award, '邀请有奖').click()


    def bind_wechat(self):
        """
        绑定微信有奖
        :return:
        """
        self.wait_element_is_visible(self.bind_award, '绑定微信有奖').click()


    def authentication(self):
        """
        实名认证
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn'):
                self.logger.info('实名认证弹窗正常')
                self.wait_element_is_visible(self.authenticate_btn_loc, '立即认证').click()
                if self.wait(MobileBy.XPATH, '//*[@text="根据国家相关法律，需要进行实名认证"]'):
                    self.wait_element_is_visible(self.realname_input_loc, '姓名').send_keys('陈铭')
                    self.wait_element_is_visible(self.idcard_input_loc, '身份证号码').send_keys('500104199807270010')
                    self.wait_element_is_visible(self.submission_btn_loc, '确认提交').click()
                    text = self.wait_element_is_visible(self.authentication_success, '获取文本信息').get_text()
                    return text
                else:
                    self.get_page_screenshot()
                    self.logger.error('实名认证页面异常')
            else:
                self.get_page_screenshot()
                self.logger.error('无需实名认证')
        except Exception as e:
            self.get_page_screenshot()
            raise e


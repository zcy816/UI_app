# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/12 19:19
# Author:xiaobin
# File:sign_in_page.py
# Software:PyCharm

import random
import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver
from page_objects.login_page import LoginPage

class SignInPage(AppBasePage, BaseCase):
    name = '签到功能'

    # 密码登录按钮
    login_tv = (MobileBy.XPATH, '//*[@text="密码登录"]')
    # 用户名输入框
    username_input_loc = (MobileBy.ID,'com.smwl.x7market:id/account_et')
    # 密码输入框
    password_input_loc = (MobileBy.ID,'com.smwl.x7market:id/login_password_et')
    # 隐私政策勾选按钮
    privacy_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/login_protocol_iv')
    # 登录按钮
    submit_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/login_ensure_tv')

    # 右上角签到按钮
    sign_in_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/under_layer_iv')
    # 签到按钮
    sign_in_btn = (MobileBy.ID,'com.smwl.x7market:id/sign_in_tv')

    # 选择第1张签到抽奖卡片
    draw_card1 = (MobileBy.XPATH, '//android.widget.RelativeLayout[1]/android.widget.RelativeLayout')
    # 选择第2张签到抽奖卡片
    draw_card2 = (MobileBy.XPATH,'//android.widget.RelativeLayout[2]/android.widget.RelativeLayout')
    # 选择第3张签到抽奖卡片
    draw_card3 = (MobileBy.XPATH, '//android.widget.RelativeLayout[3]/android.widget.RelativeLayout')

    # 抽奖结果
    result_card = (MobileBy.XPATH,'//*[@text="恭喜你获得"]')

    # 随机函数获取签到奖励
    draw_card = [draw_card1,draw_card2,draw_card3]
    n = random.choice(draw_card)

    # 立即认证
    authenticate_btn_loc = (MobileBy.XPATH, '//*[@text="立即认证"]')
    # 真实姓名
    realname_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[1]')
    # 身份证号码
    idcard_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[2]')
    # 确认提交按钮
    submission_btn_loc = (MobileBy.XPATH, '//*[@text="确认提交"]')
    # 认证成功
    authentication_success = (MobileBy.XPATH, '//*[@text="恭喜你，验证成功"]')


    def sign_in(self):
        """
        签到
        :return: toast：1、2、3、4、5
        """
        self.wait_element_is_visible(self.sign_in_btn,'签到按钮').click()


    def raffle(self):
        """
        抽奖
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/signature_reverse_cards_front_iv'):
            self.wait_element_is_visible(self.n,'随机选择一张卡片').click()
            try:
                if self.wait(MobileBy.XPATH, '//*[@text="恭喜你获得"]'):
                    text = self.wait_element_is_visible(self.result_card,'获取按钮文本').get_text()
                    self.logger.info('签到抽奖成功')
                    return text
                else:
                    self.get_page_screenshot()
                    self.logger.error('签到奖励获取异常')

            except Exception as e:
                self.get_page_screenshot()
                self.logger.error('抽奖操作异常')
                raise e
        else:
            self.logger.info('账号已签到')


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


if __name__ == '__main__':
    from appium import webdriver

    desird_caps = {
        "platformName": "Android",
        "platformVersion": "10",
        # "deviceName": "emulator-5560",
        "deviceName": "79URX19327008558",
        "appPackage": "com.smwl.x7market",
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        # 不清理缓存数据
        'noReset': True
        # 测试前后会卸载相关APP，必现搭配APP参数使用，否则会报错
        # 'fullReset': True,
        # 'app': 'D:../xx.apk'
    }
    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    page = SignInPage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('游戏')
    # page.sign_in()
    # page.raffle()

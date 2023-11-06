# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: monthcard_page.py
# @Author:hejunrong
# @Time : 2023/9/25
import random
import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver
class MonthCardPage(AppBasePage, BaseCase):
    name = '月卡页面'

    # 游戏适用弹窗title
    game_application_title = (MobileBy.ID,'com.smwl.x7market:id/tv_month_game_vouchers_title')
    # 我知道了
    know_btn_loc = (MobileBy.XPATH,'//*[@text="我知道了"]')
    # 联系客服按钮
    service_btn_loc = (MobileBy.XPATH,'//*[@text="联系客服"]')

    # 规则按钮
    rule_btn_loc = (MobileBy.XPATH,'//*[@text="规则"]')
    # 规则返回按钮
    back_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/imageview_title_left')
    # 查看不适用游戏按钮
    unsuited_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/unavailable_game_cl')
    # 查看不可用代金券游戏按钮
    disable_btn_loc = (MobileBy.XPATH,'//*[@text="点击查询不可用代金券游戏"]')
    # 0.1折专属券按钮
    arrow_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/arrow_icon_iv')

    # 周卡按钮
    weekly_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/weekly_card_cl')
    # 月卡按钮
    month_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/month_card_right_price_tv')
    # 随机选卡
    card = [weekly_btn_loc,month_btn_loc]
    c = random.choice(card)
    # 购买/续费
    buycard_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/btn_buy_card')
    # 确认购买按钮
    confirm_btn_loc = (MobileBy.XPATH,'//*[@text="确认购买"]')

    # 支付宝
    Alipay_btn_loc = (MobileBy.XPATH,'//*[@text="支付宝"]')
    # 微信支付
    WechatPay_btn_loc = (MobileBy.XPATH,'//*[@text="微信支付"]')
    # 银联在线
    UnionPay_btn_loc = (MobileBy.XPATH,'//*[@text="银联在线"]')
    # 随机支付
    pay = [Alipay_btn_loc,WechatPay_btn_loc,UnionPay_btn_loc]
    p = random.choice(pay)


    # 6元无门槛券按钮
    nothreshold_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/already_bought_daily_title_tv')
    # 月卡立返券按钮
    rebate_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/already_bought_immediately_title_tv')

    # 代金券规则按钮
    voucherrule_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/imageview_title_right')
    # 代金券title
    voucher_title_loc = (MobileBy.XPATH,"//*[@text='代金券']")


    def recommend(self):
        """
        游戏适用弹窗
        :return:
        """
        # self.wait_element_is_visible(self.monthcard_btn_loc,'小7月卡按钮').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/tv_month_game_vouchers_title'):
            text = self.wait_element_is_visible(self.game_application_title,'返回弹窗文本title').get_text()
            self.logger.info('存在游戏适用弹窗')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('没有游戏适用弹窗')


    def unsuited(self,btn_loc):
        """
        不适用游戏页面
        :return:
        """
        self.wait_element_is_visible(btn_loc,'不适用游戏').click()
        if self.wait(MobileBy.XPATH,"//*[@text='以下游戏不可用']"):
            text = self.wait_element_is_visible(self.know_btn_loc,'我知道了').get_text()
            self.logger.info('存在游戏不可用弹窗')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('没有游戏不可用弹窗')


    def payment(self):
        """
        月卡支付弹窗
        :return:
        """
        if self.wait(MobileBy.XPATH, '//*[@text="选择支付方式"]'):
            self.wait_element_is_visible(self.c,'选择周卡/月卡').click()
            self.wait_element_is_visible(self.p, '选择支付方式').click()
            self.wait_element_is_visible(self.buycard_btn_loc,'确认购买').click()
            self.logger.info('调起支付成功')
        else:
            self.get_page_screenshot()
            self.logger.error('调起支付失败')


    def result(self):
        """
        支付/续费结果
        :return: "支付成功"toast
        """
        self.wait_element_is_visible(self.confirm_btn_loc,'确认购买').click()
        self.logger.info('调起支付成功')


    def voucher(self,btn_loc):
        """
        月卡立返券/6元无门槛券
        :return:
        """
        self.wait_element_is_visible(btn_loc,'月卡立返券/6元无门槛券').click()
        if self.wait(MobileBy.XPATH,"//*[@text='待使用']") and self.wait(MobileBy.XPATH,"//*[@text='已使用']") and self.wait(MobileBy.XPATH,"//*[@text='已过期']"):
            text = self.wait_element_is_visible(self.voucher_title_loc,'获取按钮文本').get_text()
            self.logger.info('代金券页面正常')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('代金券页面异常')


    def voucher_rule(self):
        """
        代金券规则
        :return:
        """
        self.wait_element_is_visible(self.voucherrule_btn_loc,'代金券规则').click()
        if self.wait(MobileBy.XPATH, "//*[@text='小7温馨提示']"):
            text = self.wait_element_is_visible(self.know_btn_loc, '我知道了').get_text()
            self.logger.info('代金券规则弹窗正常')
            return text
        else:
            self.get_page_screenshot()
            self.logger.info('代金券规则弹窗异常')


    def monthcard_rule(self):
        """
        月卡规则页面
        :return:
        """
        self.wait_element_is_visible(self.rule_btn_loc,'月卡规则').click()
        if self.wait(MobileBy.XPATH,'//*[@text="联系客服"]'):
            text = self.wait_element_is_visible(self.service_btn_loc,'获取按钮文本').get_text()
            self.logger.info('月卡规则页面正常')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('月卡规则页面异常')


    def exclusive(self):
        """
        0.1折游戏专属券
        :return:
        """
        self.wait_element_is_visible(self.arrow_btn_loc,'0.1折游戏专属券').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/view_details_title_tv'):
            text = self.wait_element_is_visible(self.know_btn_loc, '我知道了').get_text()
            self.logger.info('0.1折游戏兑换规则弹窗正常展示')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('0.1折游戏兑换规则弹窗异常')


if __name__ == '__main__':
    desird_caps = {
        "platformName": "Android",
        "deviceName": "79URX19327008558",
        "appPackage": "com.smwl.x7market",
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        # 不清理缓存数据
        'noReset': True
        }

    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    page = NavigationPage(driver)
    page.switch_navigation('我的')
    MC = MonthCardPage(driver)
    MC.recommend()

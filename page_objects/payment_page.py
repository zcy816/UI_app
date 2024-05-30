# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: payment_page.py
# @Author: Test-hejunrong
# @Time: 2023/11/2 16:01

import random
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class PaymentPage(AppBasePage, BaseCase):
    name = '支付功能'

    # 5元
    five_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/pay_activity_tv_5')

    # 10元
    ten_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/pay_activity_tv_10')

    # 50元
    fifty_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/pay_activity_tv_50')

    # 100元
    one_hundred_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/pay_activity_tv_100')

    # 500元
    five_hundred_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/pay_activity_tv_500')

    # 1000元
    one_thousand_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/pay_activity_tv_1000')

    # 随机选择金额
    money = [five_btn_loc, ten_btn_loc, fifty_btn_loc, one_hundred_btn_loc, five_hundred_btn_loc, one_thousand_btn_loc]

    # 支付宝
    Alipay_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="支付宝"]')

    # 支付宝页面
    Alipay_content_loc = (MobileBy.ID, 'com.ali.user.mobile.security.ui:id/profit_sms_cash_title')

    # 银联在线
    UnionPay_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="银联在线"]')

    # 银联在线页面
    UnionPay_content_loc = (MobileBy.ID, 'com.unionpay:id/btn_register')

    # 关闭银联
    close_Unionpay_loc = (MobileBy.ID, 'com.unionpay:id/iv_title_left_image')

    # 微信支付
    WechatPay_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="微信支付"]')

    # 微信页面
    WechatPay_content_loc = (MobileBy.ID, 'com.tencent.mm:id/iol')

    # 随机选择支付渠道
    channel = [Alipay_btn_loc, UnionPay_btn_loc, WechatPay_btn_loc]
    channel2 = [Alipay_btn_loc, UnionPay_btn_loc]

    # 立即充值(余额)
    recharge_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/confirm_pay_tv')

    # 确认购买(月卡/云挂机/小号/开局号)
    confirm_buy_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="确认购买"]')

    # 确认购买(小号/开局号)
    # again_confirm_loc = (MobileBy.ID, 'com.smwl.x7market:id/total_wallet_pay_confirm_tv')

    # 开局号规则
    init_rule_loc = (MobileBy.ID, 'com.smwl.x7market:id/select_init_account_rule_iv')

    # 再次确认(开局号)
    again_comfirm_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    # 允许按钮
    allow_btn_loc = (MobileBy.ID, 'android:id/button1')

    def balance_rechange(self):
        """
        余额充值(随机渠道：银联/支付宝/微信)
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
                m = random.choice(self.money)
                self.wait_element_is_visible(m, '随机充值金额').click()
                p = random.choice(self.channel)
                self.wait_element_is_visible(p, '随机选择支付渠道').click()
                self.wait_element_is_visible(self.recharge_btn_loc, '立即充值').click()
                if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                    self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                    self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.delay(5)
            else:
                self.get_page_screenshot()
                self.logger.error('余额充值页面异常')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)

    def card_purchase(self):
        """
        云挂机/月卡支付(随机渠道：银联/支付宝/微信)
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
                p = random.choice(self.channel)
                self.wait_element_is_visible(p, '随机选择支付渠道').click()
                self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').click()
                if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                    self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                    self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.delay(5)
            else:
                self.get_page_screenshot()
                self.logger.error('支付页面异常')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)

    def trade_purchase(self):
        """
        交易购买(随机渠道：银联/支付宝)
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
                p = random.choice(self.channel2)
                self.wait_element_is_visible(p, '随机选择支付渠道').click()
                self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').click()
                if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                    self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                    self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.delay(5)
            else:
                self.get_page_screenshot()
                self.logger.error('支付页面异常')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)

    def init_purchase(self):
        """
        开局号(随机渠道：银联/支付宝)
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
                p = random.choice(self.channel2)
                self.wait_element_is_visible(p, '随机选择支付渠道').click()
                self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').click()
                if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                    self.wait_element_is_visible(self.init_rule_loc, '开局号规则').click()
                    self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').click()
                if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                    self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                    self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.delay(5)
            else:
                self.get_page_screenshot()
                self.logger.error('开局号支付页面异常')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)

    def payment_channels(self):
        """
        跳转支付渠道
        :return:
        """
        try:
            if self.wait(MobileBy.ID, "com.unionpay:id/btn_register"):
                text = self.wait_element_is_visible(self.UnionPay_content_loc, '获取控件文本').get_text()
                self.logger.info('跳转银联成功')
                self.wait_element_is_visible(self.close_Unionpay_loc, '关闭银联支付').click()
                return text
            elif self.wait(MobileBy.ID, "com.ali.user.mobile.security.ui:id/profit_sms_cash_title"):
                text = self.wait_element_is_visible(self.Alipay_content_loc, '获取控件文本').get_text()
                self.logger.info('跳转支付宝成功')
                return text
            elif self.wait(MobileBy.ID, 'com.tencent.mm:id/iol'):
                text = self.wait_element_is_visible(self.WechatPay_content_loc, '获取控件文本').get_text()
                self.logger.info('跳转微信成功')
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('跳转支付渠道异常')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)
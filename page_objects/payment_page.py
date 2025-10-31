# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: payment_page.py
# @Author: Test-hejunrong
# @Time: 2023/11/2 16:01

import os
import random
import subprocess
from common.base_case import BaseCase
from page_objects.download_install import DownloadInstall
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from settings import APK_DIR

class PaymentPage(AppBasePage, BaseCase):
    name = '支付功能'

    # 10元
    ten_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("10")')

    # 50元
    fifty_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("50")')

    # 100元
    one_hundred_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("100")')

    # 500元
    five_hundred_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("500")')

    # 1000元
    one_thousand_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("1,000")')

    # 2000元
    two_thousand_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("2,000")')

    # 随机选择金额
    money = [ten_btn_loc, fifty_btn_loc, one_hundred_btn_loc, five_hundred_btn_loc, one_thousand_btn_loc, two_thousand_btn_loc]

    # 支付宝
    Alipay_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("支付宝")')

    # 支付宝页面
    Alipay_content_loc = (MobileBy.ID, 'com.ali.user.mobile.security.ui:id/profit_sms_cash_title')

    # 银联在线
    UnionPay_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("银联在线")')

    # 银联在线页面
    UnionPay_content_loc = (MobileBy.ID, 'com.unionpay:id/btn_register')

    # 关闭银联
    close_Unionpay_loc = (MobileBy.ID, 'com.unionpay:id/iv_title_left_image')

    # 微信支付
    WechatPay_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("微信支付")')

    # 随机选择支付渠道
    channel = [Alipay_btn_loc, UnionPay_btn_loc, WechatPay_btn_loc]
    channel2 = [Alipay_btn_loc, UnionPay_btn_loc]

    # 确认支付
    confirm_pay_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("确认支付")')

    # 确认购买(月卡/云挂机/交易/开局号)
    confirm_buy_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("确认购买")')

    # 开局号规则
    init_rule_loc = (MobileBy.ID, 'com.smwl.x7market:id/select_init_account_rule_iv')

    # 更新按钮
    update_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("更新")')

    # 安装按钮
    install_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("安装")')

    # 返回按钮
    back_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_back_iv')

    def uninstall_plugin(self):
        """
        卸载微信支付插件
        :return:
        """
        device_id = self.get_device_id()
        subprocess.Popen(f"adb -s {device_id} shell pm uninstall com.smwl.x7xjoffi", shell=True, stdout=subprocess.PIPE)
        self.logger.info('微信支付插件卸载成功')
        return device_id

    def install_old_plugin(self):
        """
        安装旧版微信支付插件
        :return:
        """
        device_id = self.get_device_id()
        plugin_path = os.path.abspath(os.path.join(APK_DIR, 'x7xiof.apk'))
        subprocess.Popen(f"adb -s {device_id} install {plugin_path}", shell=True, stdout=subprocess.PIPE)

    def plugin_switch_by_wechat(self):
        """
        插件跳转微信支付
        :return:
        """
        self.system_allow_permission()
        down = DownloadInstall(self.driver, self.udid)
        down.app_install(10)
        self.wait_element_is_visible(self.back_btn_loc, '返回').click()
        self.wait_element_is_visible(self.confirm_pay_loc, '确认支付').click()
        self.system_allow_permission()
        self.delay(5)
        if self.get_current_package() == 'com.tencent.mm':
            text = '跳转成功'
            self.logger.info('跳转微信成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('跳转支付渠道异常')
            return None

    def reassembly_wechat_plugins(self):
        """
        重装微信支付插件
        :return:
        """
        try:
            # 卸载插件
            self.uninstall_plugin()
            # 拉起微信支付,安装插件
            m = random.choice(self.money)
            self.wait_element_is_visible(m, '随机充值金额').click()
            self.delay(0.5)
            self.wait_element_is_visible(self.WechatPay_btn_loc, '微信支付').click()
            self.wait_element_is_visible(self.confirm_pay_loc, '确认支付').click()
            # 跳转微信支付
            text = self.plugin_switch_by_wechat()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)
            raise e

    def update_wechat_plugins(self):
        """
        更新微信支付插件
        :return:
        """
        try:
            # 卸载插件
            self.uninstall_plugin()
            # 安装旧版本插件
            self.install_old_plugin()
            # 拉起微信支付,更新插件
            m = random.choice(self.money)
            self.wait_element_is_visible(m, '随机充值金额').click()
            self.delay(0.5)
            self.wait_element_is_visible(self.WechatPay_btn_loc, '微信支付').click()
            self.wait_element_is_visible(self.confirm_pay_loc, '确认支付').click()
            self.wait_element_is_visible(self.update_btn_loc, '更新').click()
            self.delay(3)
            self.wait_element_is_visible(self.install_btn_loc, '安装').click()
            # 跳转微信支付
            text = self.plugin_switch_by_wechat()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)
            raise e

    def balance_recharge(self):
        """
        余额充值(随机渠道：银联/支付宝/微信)
        :return:
        """
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("1,000")', 30) and self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("微信支付")', 30):
                m = random.choice(self.money)
                self.wait_element_is_visible(m, '随机充值金额').click()
                p = random.choice(self.channel)
                self.wait_element_is_visible(p, '随机选择支付渠道').click()
                self.delay(1)
                self.wait_element_is_visible(self.confirm_pay_loc, '确认支付').click()
                self.system_allow_permission()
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
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("支付方式")', 30) and self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("微信支付")', 30):
                p = random.choice(self.channel)
                self.wait_element_is_visible(p, '随机选择支付渠道').click()
                self.delay(1)
                self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').click()
                self.system_allow_permission()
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
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("支付方式")', 30) and self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("银联在线")', 30):
                p = random.choice(self.channel2)
                self.wait_element_is_visible(p, '随机选择支付渠道').click()
                self.delay(1)
                self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').click()
                self.system_allow_permission()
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
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("支付方式")', 30) and self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("银联在线")', 30):
                p = random.choice(self.channel2)
                self.wait_element_is_visible(p, '随机选择支付渠道').click()
                self.delay(1)
                self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').click()
                if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                    self.wait_element_is_visible(self.init_rule_loc, '开局号规则').click()
                    self.delay(1)
                    self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').double_click()
                self.system_allow_permission()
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
            elif self.get_current_package() == 'com.tencent.mm':
                text = '跳转成功'
                self.logger.info('跳转微信成功')
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('跳转支付渠道异常')
                return None
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)
            raise e

# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: payment_page.py
# @Author:hejunrong
# @Time : 2023/11/2 16:01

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
    m = random.choice(money)

    # 自定义金额输入框
    other_price_input = (MobileBy.ID, 'com.smwl.x7market:id/pay_activity_et_other_price')

    # 支付宝
    Alipay_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="支付宝"]')

    # 银联在线
    UnionPay_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="银联在线"]')

    # 微信支付
    WechatPay_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="微信支付"]')

    # 随机支付
    pay = [Alipay_btn_loc, WechatPay_btn_loc, UnionPay_btn_loc]
    p = random.choice(pay)

    # 立即充值(余额)
    b_confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/confirm_pay_tv')

    # 周卡按钮
    weekly_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/weekly_card_cl')

    # 月卡按钮
    month_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/month_card_right_price_tv')

    # 随机选卡
    card = [weekly_btn_loc, month_btn_loc]
    c = random.choice(card)

    # 购买/续费
    buycard_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/btn_buy_card')

    # 确认购买(月卡)
    m_confirm_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="确认购买"]')

    # 支付宝页面
    Alipay_content_loc = (MobileBy.ID, 'com.ali.user.mobile.security.ui:id/profit_sms_cash_title')

    # 银联在线页面
    UnionPay_content_loc = (MobileBy.ID, 'com.unionpay:id/btn_register')

    # 关闭银联
    close_Unionpay_loc = (MobileBy.ID, 'com.unionpay:id/iv_title_left_image')

    # 微信页面
    WechatPay_content_loc = (MobileBy.ID, 'com.tencent.mm:id/iol')

    # 关闭微信
    close_WechatPay_loc = (MobileBy.XPATH,'//android.widget.Button[@content-desc="返回"]')

    # 角色购买
    role_buy_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/roledetail_btn_buy')

    # 已阅读买家须知
    already_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_shouchong_iv')

    # 购买(小号)
    s_buy_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_deal_notices_btn_ensure')

    # 继续购买
    continue_buy_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    # 确认购买(小号/开局号)
    s_confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/total_wallet_pay_confirm_tv')

    # 开局号
    init_account_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/init_account_area_tv"])[1]')

    # 购买(开局号)
    i_buy_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/init_account_buy')

    # 开局号规则
    init_account_rule = (MobileBy.ID, 'com.smwl.x7market:id/select_init_account_rule_iv')

    # 再次确认(开局号)
    i_payment_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    # 允许按钮
    allow_btn_loc = (MobileBy.ID, 'android:id/button1')

    # 返回按钮
    back_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/imageview_title_left')

    def balance_rechange_alipay(self):
        """
        余额充值(支付宝)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.m, '随机充值金额').click()
            self.wait_element_is_visible(self.Alipay_btn_loc, '支付宝').click()
            self.wait_element_is_visible(self.b_confirm_btn_loc, '立即充值').click()
            while True:
                if self.wait(MobileBy.ID, "com.ali.user.mobile.security.ui:id/profit_sms_cash_title"):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.Alipay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def balance_rechange_wechatpay(self):
        """
        余额充值(微信支付)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.m, '随机充值金额').click()
            self.wait_element_is_visible(self.WechatPay_btn_loc, '微信支付').click()
            self.wait_element_is_visible(self.b_confirm_btn_loc, '立即充值').click()
            if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
            else:
                pass
            while True:
                if self.wait(MobileBy.ID, 'com.tencent.mm:id/iol'):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.WechatPay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def balance_rechange_unionpay(self):
        """
        余额充值(银联支付)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.m, '随机充值金额').click()
            self.wait_element_is_visible(self.UnionPay_btn_loc, '银联在线').click()
            self.wait_element_is_visible(self.b_confirm_btn_loc, '立即充值').click()
            if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
            else:
                pass
            while True:
                if self.wait(MobileBy.ID, "com.unionpay:id/btn_register"):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.UnionPay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def buycard_alipay(self):
        """
        月卡购买(支付宝)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.Alipay_btn_loc, '支付宝').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc, '确认购买').click()
            while True:
                if self.wait(MobileBy.ID, "com.ali.user.mobile.security.ui:id/profit_sms_cash_title"):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.Alipay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def buycard_unionpay(self):
        """
        月卡购买(银联在线)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.UnionPay_btn_loc, '银联在线').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc, '确认购买').click()
            if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
            else:
                pass
            while True:
                if self.wait(MobileBy.ID, "com.unionpay:id/btn_register"):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.UnionPay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def buycard_wechatpay(self):
        """
        月卡购买(微信支付)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.WechatPay_btn_loc, '微信支付').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc, '确认购买').click()
            if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
            else:
                pass
            while True:
                if self.wait(MobileBy.ID,'com.tencent.mm:id/iol'):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.WechatPay_content_loc,'获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def renewalcard_alipay(self):
        """
        月卡续费(支付宝)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.Alipay_btn_loc, '支付宝').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc, '确认购买').click()
            while True:
                if self.wait(MobileBy.ID, "com.ali.user.mobile.security.ui:id/profit_sms_cash_title"):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.Alipay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def renewalcard_unionpay(self):
        """
        月卡续费(银联支付)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.UnionPay_btn_loc, '银联支付').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc, '确认购买').click()
            if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
            else:
                pass
            while True:
                if self.wait(MobileBy.ID,"com.unionpay:id/btn_register"):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.UnionPay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def renewalcard_wechatpay(self):
        """
        月卡续费(微信支付)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.WechatPay_btn_loc, '微信支付').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc, '确认购买').click()
            if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
            else:
                pass
            while True:
                if self.wait(MobileBy.ID, 'com.tencent.mm:id/iol'):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.WechatPay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def trade_payment(self):
        """
        交易系统跳转支付
        :return:
        """
        self.wait_element_is_visible(self.role_buy_btn_loc, '角色购买').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_deal_notices_title'):
            self.wait_element_is_visible(self.s_buy_btn_loc, '购买').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv'):
                self.wait_element_is_visible(self.continue_buy_loc, '继续购买').click()
                self.logger.info('跳转支付页面')
            else:
                pass
            self.delay(5)
            self.logger.info('调起支付成功')
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def trade_alipay(self):
        """
        交易购买(支付宝)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.Alipay_btn_loc, '支付宝').click()
            self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            while True:
                if self.wait(MobileBy.ID, "com.ali.user.mobile.security.ui:id/profit_sms_cash_title"):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.Alipay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def trade_unionpay(self):
        """
        交易购买(银联在线)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.UnionPay_btn_loc, '银联在线').click()
            self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            if self.wait(MobileBy.ID, 'com.miui.securitycenter:id/parentPanel'):
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
            else:
                pass
            while True:
                if self.wait(MobileBy.ID, "com.unionpay:id/btn_register"):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.UnionPay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def initaccount_buy(self):
        """
        开局号跳转支付
        :return:
        """
        if self.wait(MobileBy.XPATH, '//*[@text="开局号详情"]'):
            self.wait_element_is_visible(self.i_buy_btn_loc, '购买').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv'):
                self.wait_element_is_visible(self.continue_buy_loc, '继续购买').click()
                self.logger.info('跳转支付页面')
            else:
                pass
        else:
            self.get_page_screenshot()
            self.logger.error('跳转支付页面失败')

    def initaccount_free(self):
        """
        开局号(首次购买免费)
        :return:
        toast:支付成功
        """
        if self.wait(MobileBy.XPATH, '//*[@text="钱包支付"]'):
            self.wait_element_is_visible(self.init_account_rule, '开局号规则').click()
            self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            self.wait_element_is_visible(self.i_payment_btn_loc, '再次确认').click()
        else:
            self.get_page_screenshot()
            self.logger.error('开局号购买异常')

    def initaccount_alipay(self):
        """
        开局号(支付宝)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.Alipay_btn_loc, '支付宝').click()
            self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                self.wait_element_is_visible(self.init_account_rule, '开局号规则').click()
                self.delay(1)
                self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            else:
                pass
            while True:
                if self.wait(MobileBy.ID, "com.ali.user.mobile.security.ui:id/profit_sms_cash_title"):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.Alipay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('开局号购买异常')

    def initaccount_unionpay(self):
        """
        开局号(银联在线)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.UnionPay_btn_loc, '银联在线').click()
            self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                self.wait_element_is_visible(self.init_account_rule, '开局号规则').click()
                self.delay(1)
                self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            else:
                pass
            while True:
                if self.wait(MobileBy.ID, "com.unionpay:id/btn_register"):
                    break
                else:
                    continue
            text = self.wait_element_is_visible(self.UnionPay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('开局号购买异常')

    def close_unionpay(self):
        """
        关闭银联页面
        :return:
        """
        self.wait_element_is_visible(self.close_Unionpay_loc,'关闭银联支付').click()

    def close_resultpage(self):
        """
        关闭支付结果页面
        :return:
        """
        while True:
            if self.wait(MobileBy.XPATH,'//android.view.View[@text="支付失败"]'):
                break
            else:
                continue
        self.wait_element_is_visible(self.back_btn_loc, '返回').click()

    def check_initpage(self):
        """
        判断是否在开局号支付页面
        :return:
        """
        if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="开局号详情"]'):
            self.wait_element_is_visible(self.i_buy_btn_loc, '购买').click()
        else:
            pass

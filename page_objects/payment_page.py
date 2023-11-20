# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: payment_page.py
# @Author:hejunrong
# @Time : 2023/11/2 16:01
import random
import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from page_objects.Recovery_page import RecoveryPage
from appium import webdriver

class PaymentPage(AppBasePage, BaseCase):
    name = '支付功能'

    # 5元
    five_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/pay_activity_tv_5')

    # 10元
    ten_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/pay_activity_tv_10')

    # 50元
    fifty_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/pay_activity_tv_50')

    # 100元
    one_hundred_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/pay_activity_tv_100')

    # 500元
    five_hundred_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/pay_activity_tv_500')

    # 1000元
    one_thousand_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/pay_activity_tv_1000')

    # 随机选择金额
    money = [five_btn_loc,ten_btn_loc,fifty_btn_loc,one_hundred_btn_loc,five_hundred_btn_loc,one_thousand_btn_loc]
    m = random.choice(money)

    # 自定义金额输入框
    other_price_input = (MobileBy.ID,'com.smwl.x7market:id/pay_activity_et_other_price')

    # 支付宝
    Alipay_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/pay_way_badge_iv')

    # 银联在线
    UnionPay_btn_loc = (MobileBy.XPATH,'//*[@text="银联在线"]')

    # 微信支付
    WechatPay_btn_loc = (MobileBy.XPATH,'//*[@text="微信支付"]')

    # 随机支付
    pay = [Alipay_btn_loc, WechatPay_btn_loc, UnionPay_btn_loc]
    p = random.choice(pay)

    # 立即充值(余额)
    b_confirm_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/confirm_pay_tv')

    # 周卡按钮
    weekly_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/weekly_card_cl')

    # 月卡按钮
    month_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/month_card_right_price_tv')

    # 随机选卡
    card = [weekly_btn_loc, month_btn_loc]
    c = random.choice(card)

    # 购买/续费
    buycard_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/btn_buy_card')

    # 确认购买(月卡)
    m_confirm_btn_loc = (MobileBy.XPATH,'//*[@text="确认购买"]')

    # 支付宝页面
    Alipay_content_loc = (MobileBy.ID,'com.ali.user.mobile.security.ui:id/profit_sms_cash_title')

    # 银联在线页面
    Unionpay_content_loc = (MobileBy.ID,'com.unionpay:id/btn_register')

    # 微信支付中间页
    # WechatPay_content_loc = (MobileBy.XPATH, "//android.widget.TextView[contains(@text,'请在微信中进行支付')]")
    # WechatPay_content_loc = (MobileBy.XPATH, "//*[contains(@text,'请在微信中进行支付')]")

    # 微信支付页面
    WechatPay_content_loc = (MobileBy.ID, "com.tencent.mm:id/iol")

    # 角色购买
    role_buy_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/roledetail_btn_buy')

    # 已阅读买家须知
    already_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/dialog_shouchong_iv')

    # 购买(小号)
    s_buy_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_deal_notices_btn_ensure')

    # 继续购买
    continue_buy_loc = (MobileBy.ID,'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    # 确认购买(小号/开局号)
    s_confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/total_wallet_pay_confirm_tv')

    # 开局号
    init_account_loc = (MobileBy.XPATH,'(//android.widget.TextView[@resource-id="com.smwl.x7market:id/init_account_area_tv"])[1]')

    # 购买(开局号)
    i_buy_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/init_account_buy')

    # 开局号规则
    init_account_rule = (MobileBy.ID,'com.smwl.x7market:id/select_init_account_rule_iv')

    # 再次确认(开局号)
    i_payment_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/dialog_user_realname_ensure_btn')


    def balance_rechange(self):
        """
        个人中心-余额充值
        :return:
        toast1:正在唤起支付宝支付
        toast2:正在唤起银联支付
        toast2:正在唤起微信支付
        """
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.m,'选择充值金额').click()
            self.wait_element_is_visible(self.p,'选择支付方式').click()
            self.wait_element_is_visible(self.b_confirm_btn_loc,'立即充值').click()
            self.logger.info('调起支付成功')
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')


    def monthcard_Alipay(self):
        """
        月卡支付--支付宝
        :return:
        """
        self.wait_element_is_visible(self.c,'选择周卡/月卡').click()
        self.wait_element_is_visible(self.buycard_btn_loc, '购买').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.Alipay_btn_loc,'支付宝').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc,'确认购买').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.Alipay_content_loc,'获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def monthcard_UnionPay(self):
        """
        月卡支付--银联在线
        :return:
        """
        self.wait_element_is_visible(self.c, '选择周卡/月卡').click()
        self.wait_element_is_visible(self.buycard_btn_loc, '购买').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.UnionPay_btn_loc, '银联在线').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc, '确认购买').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.Unionpay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')

    def monthcard_WechatPay(self):
        """
        月卡支付--微信支付
        :return:
        """
        self.wait_element_is_visible(self.c, '选择周卡/月卡').click()
        self.wait_element_is_visible(self.buycard_btn_loc, '购买').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.WechatPay_btn_loc, '微信支付').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc, '确认购买').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.WechatPay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')


    def monthcard_renewal_Alipay(self):
        """
        月卡续费--支付宝
        :return:
        """
        self.wait_element_is_visible(self.buycard_btn_loc, '续费').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.c, '选择周卡/月卡').click()
            self.wait_element_is_visible(self.Alipay_btn_loc,'支付宝').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc,'确认购买').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.Alipay_content_loc,'获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')


    def monthcard_renewal_UnionPay(self):
        """
        月卡续费--银联支付
        :return:
        """
        self.wait_element_is_visible(self.buycard_btn_loc, '续费').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.c, '选择周卡/月卡').click()
            self.wait_element_is_visible(self.UnionPay_btn_loc,'银联支付').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc,'确认购买').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.Unionpay_content_loc,'获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')


    def monthcard_renewal_WechatPay(self):
        """
        月卡续费--微信支付
        :return:
        """
        self.wait_element_is_visible(self.buycard_btn_loc, '续费').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.c, '选择周卡/月卡').click()
            self.wait_element_is_visible(self.WechatPay_btn_loc,'微信支付').click()
            self.wait_element_is_visible(self.m_confirm_btn_loc,'确认购买').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.WechatPay_content_loc,'获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')


    def trade_buy(self):
        """
        交易系统-跳转支付页面
        :return:
        """
        self.wait_element_is_visible(self.role_buy_btn_loc, '角色购买').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_deal_notices_title'):
            self.wait_element_is_visible(self.already_btn_loc, '已阅读买家须知').click()
            self.wait_element_is_visible(self.s_buy_btn_loc, '购买').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv'):
                self.wait_element_is_visible(self.continue_buy_loc,'继续购买').click()
                self.logger.info('跳转支付页面')
            else:
                pass
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')


    def trade_Alipay(self):
        """
        交易系统-支付宝付费
        :return:
        toast:正在唤起支付宝支付
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.Alipay_btn_loc, '支付宝').click()
            self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.Alipay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')


    def trade_UnionPay(self):
        """
        交易系统-银联付费
        :return:
        toast:正在唤起银联支付
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.UnionPay_btn_loc, '银联在线').click()
            self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.Unionpay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('支付页面异常')


    def init_account_buy(self):
        """
        开局号-跳转支付页面
        :return:
        """
        if self.wait(MobileBy.XPATH,'//*[@text="开局号详情"]'):
            self.wait_element_is_visible(self.i_buy_btn_loc, '购买').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv'):
                self.wait_element_is_visible(self.continue_buy_loc,'继续购买').click()
                self.logger.info('跳转支付页面')
            else:
                pass
        else:
            self.get_page_screenshot()
            self.logger.error('跳转支付页面失败')


    def init_account_free(self):
        """
        开局号--免费(首次购买)
        :return:
        toast:支付成功
        """
        if self.wait(MobileBy.XPATH,'//*[@text="钱包支付"]'):
            self.wait_element_is_visible(self.init_account_rule,'开局号规则').click()
            self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            self.wait_element_is_visible(self.i_payment_btn_loc, '再次确认').click()
            # if self.wait(MobileBy.ID,'com.smwl.x7market:id/pay_success_title_tv'):
            #     self.logger.info('购买成功')
            # else:
            #     self.get_page_screenshot()
            #     self.logger.error('购买失败')
        else:
            self.get_page_screenshot()
            self.logger.error('开局号购买异常')


    def init_account_Alipay(self):
        """
        开局号--支付宝付费(二次购买)
        :return:
        toast:正在唤起支付宝支付
        """
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.Alipay_btn_loc, '支付宝').click()
            self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.Alipay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('开局号购买异常')


    def init_account_UnionPay(self):
        """
        开局号--银联付费(二次购买)
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/pay_way_choose_title'):
            self.wait_element_is_visible(self.UnionPay_btn_loc,'银联在线').click()
            self.wait_element_is_visible(self.s_confirm_btn_loc, '确认购买').click()
            self.delay(3)
            text = self.wait_element_is_visible(self.Unionpay_content_loc, '获取控件文本').get_text()
            self.logger.info('调起支付成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('开局号购买异常')


if __name__ == '__main__':
    from appium import webdriver
    from appium.webdriver.common.mobileby import MobileBy
    from common.base_case import BaseCase
    from page_objects.Game_page import GamePage


    desird_caps = {
        "platformName": "Android",
        "deviceName": "79URX19327008558",
        "appPackage": "com.smwl.x7market",
        # "automationName": 'UIAutomator2',
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        "unicodeKeyboard": True,
        # 不清理缓存数据
        'noReset': True
        # 测试前后会卸载相关APP，必现搭配APP参数使用，否则会报错
        # 'fullReset': True,
        # 'app': 'D:../xx.apk'
    }

    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    page = RecoveryPage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('回收')
    page.enter_init_account_details()
    pp = PaymentPage(driver)
    pp.init_account_buy()
    pp.init_account_UnionPay()
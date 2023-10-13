#!/anaconda3/envs/FEALPy/bin python3.8
# -*- coding: utf-8 -*-
# ---
# @Software: PyCharm
# @File: monthcard_page.py
# @Author: ---
# @Institution: --- University, ---, China
# @E-mail: ---@---.com, ---@---.edu.cn
# @Site: 
# @Time: 9月 25, 2023
# ---
import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver
class MonthCardPage(AppBasePage, BaseCase):
    name = '月卡页面'

# 游戏适用弹窗title
    game_title_loc = (MobileBy.ID,'com.smwl.x7market:id/tv_month_game_vouchers_title')
# 我知道了
    know_loc = (MobileBy.XPATH,'//*[@text="我知道了"]')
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
    weekly_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/weekly_card_right_price_tv')
# 月卡按钮
    month_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/month_card_right_price_tv')
# 立即购买/月卡续费按钮
    buy_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/btn_buy_card')
# 确认购买按钮
    confirm_btn_loc = (MobileBy.XPATH,'//*[@text="确认购买"]')

# 6元无门槛券按钮
    nothreshold_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/already_bought_daily_title_tv')
# 月卡立返券按钮
    rebate_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/already_bought_immediately_title_tv')
# 代金券规则按钮
    voucherrule_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/imageview_title_right')
# 代金券title
    voucher_title_loc = (MobileBy.XPATH,"//*[@text='代金券']")

    # 判断是否存在游戏适用弹窗
    def recommend(self):
        # self.wait_element_is_visible(self.monthcard_btn_loc,'小7月卡按钮').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/tv_month_game_vouchers_title'):
            text = self.wait_element_is_visible(self.game_title_loc,'返回弹窗文本title').get_text()
            self.logger.info('存在游戏适用弹窗')
            return text
        else:
            self.logger.error('没有游戏适用弹窗')
            self.get_page_screenshot()


    # 判断用户是否为月卡用户
    # def user(self):
    #     try:
    #         if self.wait(MobileBy.XPATH, "//*[@text='未开通']"):
    #             self.logger.info('普通用户')
    #
    #             try:
    #                 if self.wait(MobileBy.ID,"com.smwl.x7market:id/privilege_title_iv"):
    #                     self.logger.info('普通用户月卡页面正常')
    #                 else:
    #                     self.logger.error('普通用户月卡页面异常')
    #                     self.get_page_screenshot()
    #             except Exception as e:
    #                 self.get_page_screenshot()
    #                 raise e
    #
    #         else:
    #             self.wait(MobileBy.XPATH, "//*[@text='已开通']")
    #             self.logger.info('月卡用户')
    #
    #             try:
    #                 if self.wait(MobileBy.ID, "com.smwl.x7market:id/privilege_title_iv"):
    #                     self.logger.info('月卡用户月卡页面正常')
    #                 else:
    #                     self.logger.error('月卡用户月卡页面异常')
    #                     self.get_page_screenshot()
    #
    #             except Exception as e:
    #                 self.get_page_screenshot()
    #                 raise e
    #
    #     except Exception as e:
    #         self.get_page_screenshot()
    #         raise e

    def unsuited(self): #查看不适用游戏页面
        self.wait_element_is_visible(self.unsuited_btn_loc).click()
        if self.wait(MobileBy.XPATH,"//*[@text='以下游戏不可用']"):
            text = self.wait_element_is_visible(self.know_loc,'我知道了').get_text()
            self.logger.info('存在游戏不可用弹窗')
            return text
        else:
            self.logger.error('没有游戏不可用弹窗')
            self.get_page_screenshot()

    # 月卡支付/续费
    def payment(self):
        self.wait_element_is_visible(self.weekly_btn_loc,'点击周卡按钮').click()
        self.wait_element_is_visible(self.buy_btn_loc,'点击购买/续费按钮').click()
        if self.wait(MobileBy.XPATH,'//*[@text="选择支付方式"]'):
            self.logger.info('支付弹窗正常')
        else:
            self.logger.error('支付弹窗异常')
            self.get_page_screenshot()
    # 查看支付结果
        self.wait_element_is_visible(self.confirm_btn_loc).click()

        if self.wait(MobileBy.XPATH,'//*[@class="android.widget.Toast"]'):
            self.logger.info('支付成功')
            return self.get_toast_msg()
        else:
            self.logger.error('支付失败')
            self.get_page_screenshot()
            return self.get_toast_msg()

    # 查看6元无门槛券
    def voucher1(self):
        self.wait_element_is_visible(self.nothreshold_btn_loc,'6元无门槛券').click()
        if self.wait(MobileBy.XPATH, "//*[@text='待使用']") and self.wait(MobileBy.XPATH, "//*[@text='已使用']") and self.wait(MobileBy.XPATH, "//*[@text='已过期']"):
            text1 = self.wait_element_is_visible(self.voucher_title_loc,'代金券title').get_text()
            self.logger.info('代金券页面正常')
        else:
            self.logger.error('代金券页面异常')
            self.get_page_screenshot()
    # 代金券规则
        self.wait_element_is_visible(self.voucherrule_btn_loc).click()
        if self.wait(MobileBy.XPATH, "//*[@text='小7温馨提示']"):
            text2 = self.wait_element_is_visible(self.know_loc, '我知道了').get_text()
            self.logger.info('代金券规则弹窗正常')
        else:
            self.logger.info('代金券规则弹窗异常')
            self.get_page_screenshot()
        return text1,text2

    # 查看月卡立返券
    def voucher2(self):
        self.wait_element_is_visible(self.nothreshold_btn_loc,'月卡立返券').click()
        if self.wait(MobileBy.XPATH, "//*[@text='待使用']") and self.wait(MobileBy.XPATH, "//*[@text='已使用']") and self.wait(MobileBy.XPATH, "//*[@text='已过期']"):
            text1 = self.wait_element_is_visible(self.voucher_title_loc,'代金券title').get_text()
            self.logger.info('代金券页面正常')
        else:
            self.logger.error('代金券页面异常')
            self.get_page_screenshot()
    # 代金券规则
        self.wait_element_is_visible(self.voucherrule_btn_loc).click()
        if self.wait(MobileBy.XPATH, "//*[@text='小7温馨提示']"):
            text2 = self.wait_element_is_visible(self.know_loc, '我知道了').get_text()
            self.logger.info('代金券规则弹窗正常')
        else:
            self.logger.info('代金券规则弹窗异常')
            self.get_page_screenshot()
        return text1,text2

    # 查看月卡规则页面
    def rule(self):
        self.wait_element_is_visible(self.rule_btn_loc,'点击月卡规则按钮').click()
        if self.wait(MobileBy.XPATH,'//*[@text="联系客服"]'):
            text1 = self.wait_element_is_visible(self.service_btn_loc,'获取按钮文本').get_text()
            self.logger.info('规则页面正常')
        else:
            self.logger.error('规则页面异常')
            self.get_page_screenshot()
        self.wait_element_is_visible(self.disable_btn_loc,'点击不适用游戏按钮').click()
        if self.wait(MobileBy.XPATH, "//*[@text='以下游戏不可用']"):
            text2 = self.wait_element_is_visible(self.know_loc, '我知道了').get_text()
            self.logger.info('存在游戏不可用弹窗')
            return text1,text2
        else:
            self.logger.error('没有游戏不可用弹窗')
            self.get_page_screenshot()

    # 查看0.1折游戏专属券
    def exclusive(self):
        self.wait_element_is_visible(self.arrow_btn_loc).click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/view_details_title_tv'):
            text = self.wait_element_is_visible(self.know_loc, '我知道了').get_text()
            self.logger.info('0.1折游戏兑换规则弹窗正常')
            return text
        else:
            self.logger.error('0.1折游戏兑换规则弹窗异常')
            self.get_page_screenshot()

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

    # driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    # page = NavigationPage(driver)
    # page.switch_navigation('我的')
    # MC = MonthCardPage(driver)
    # MC.recommend()
    # MC.user()
    # MC.unsuited()
    # MC.payment()
    # MC.voucher()
    # MC.rule()
    # MC.exclusive()
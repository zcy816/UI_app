# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/16 17:14
# Author:Test-hejunrong
# File:My_page.py
# Software:PyCharm

import random
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class MyPage(AppBasePage, BaseCase):
    name = '我的页面'

    # 进入登录页面的按钮
    login_page_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("未登录")')

    # 设置抽屉页按钮
    settings_drawer_loc = (MobileBy.ID, 'com.smwl.x7market:id/set_iv')

    # 设置按钮
    settings_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("设置")')

    # 登录名称
    nick_name_loc = (MobileBy.ID, 'com.smwl.x7market:id/user_name_tv')

    # 小7月卡icon
    month_card_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/mine_vip_iv')

    # 联系客服按钮
    service_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_mine_service_tv')

    # 输入文本
    input_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/editTextMessage')

    # 下载管理
    download_management_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/download_iv')

    # 消息
    message_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/mine_message_iv')

    # 删除按钮
    delete_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("删除")')

    # 勾选消息
    select_message_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/item_messagecenter_delete_cb").instance(0)')

    # 个人主页
    personal_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_mine_home_page_tv')

    # 代金券
    voucher_btn_loc = (MobileBy.ID, "com.smwl.x7market:id/voucher_to_be_used_tv")

    # 待使用
    not_used_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("待使用")')

    # 已使用
    used_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("已使用")')

    # 已过期
    expired_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("已过期")')

    # 余额
    balance_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/mine_balance')

    # 两周内
    two_weeks_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("两周内")')

    # 我玩过的
    played_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我玩过的")')

    # 下载/安装/打开
    download_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/mine_download_helper_tv").instance(0)')

    # 预约的
    reserve_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("预约的")')

    # 去预约
    go_reserve_loc = (MobileBy.ID, 'com.smwl.x7market:id/common_no_data_to_next_tv')

    # 预约按钮
    first_reserve_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/subscribe_tv").instance(0)')

    # 确定按钮
    confirm_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("确定")')

    # 一键获取
    get_permission_loc = (MobileBy.ID, 'com.smwl.x7market:id/request_tv')

    # 我的
    mine_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我的")')

    # 未上线
    not_online_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/mine_bottom_right_des_tv").instance(0)')

    # 取消预约
    cancel_reserve_loc = (MobileBy.ID, 'com.smwl.x7market:id/mine_cancel_iv')

    # 云挂机
    cloud_onhook_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/mine_clould_onhook_tv").instance(0)')

    # 双开
    double_open_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/mine_quick_play_tv").instance(0)')

    # 6元无门槛券
    no_threshold_voucher_loc = (MobileBy.ID, 'com.smwl.x7market:id/already_bought_daily_title_tv')

    # 月卡立返券
    rebate_voucher_loc = (MobileBy.ID, 'com.smwl.x7market:id/already_bought_immediately_title_tv')

    # 随机选择代金券
    voucher = [no_threshold_voucher_loc, rebate_voucher_loc]

    # 周卡按钮
    weekly_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/weekly_card_cl')

    # 月卡按钮
    month_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/month_card_right_price_tv')

    # 随机选卡
    card = [weekly_btn_loc, month_btn_loc]

    # 购买/续费
    buy_or_renew = (MobileBy.ID, 'com.smwl.x7market:id/btn_buy_card')

    # 我知道了
    know_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我知道了")')

    # 无设备购买(云挂机)
    cloud_buy_loc = (MobileBy.ID, 'com.smwl.x7market:id/fragment_cloud_on_hook_purchase_device_tv')

    # 有设备续费(云挂机)
    cloud_renew_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("续费")')

    # 前往购买(云挂机)
    go_buy_loc = (MobileBy.ID, 'com.smwl.x7market:id/no_support_cloud_game_sure_tv')

    # 天卡
    day_card_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/back_rl").instance(0)')

    # 周卡
    week_card_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/back_rl").instance(1)')

    # 月卡
    month_card_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/back_rl").instance(2)')

    # 季卡
    season_card_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/back_rl").instance(3)')

    # 随机选卡
    cloud_card = [day_card_loc, week_card_loc, month_card_loc, season_card_loc]

    def enter_login_page(self):
        """
        进入登录页面
        :return:
        """
        self.wait_element_is_visible(self.login_page_loc, '点击未登录').click()
        if not self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("未登录")', 10):
            self.logger.info('已进入登录页面')
        else:
            self.get_page_screenshot()
            self.logger.error('未进入登录页面')

    def is_login(self):
        """
        判断登陆状态
        :return:
        """
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("未登录")'):
            return True
        else:
            return False

    def enter_settings_drawer(self):
        """
        进入设置抽屉
        :return:
        """
        self.wait_element_is_visible(self.settings_drawer_loc, '进入设置抽屉').click()

    def enter_settings_page(self):
        """
        进入设置页面
        :return:
        """
        self.wait_element_is_visible(self.settings_drawer_loc, '进入设置抽屉').click()
        text = self.wait_element_is_visible(self.settings_btn_loc, '设置').get_text()
        self.wait_element_is_visible(self.settings_btn_loc, '进入设置页面').click()
        return text

    def get_nick_name(self):
        """
        获取用户昵称
        :return:
        """
        return self.wait_element_is_visible(self.nick_name_loc, '获取用户昵称').get_text()

    def enter_personal_page(self):
        """
        进入个人主页
        :return:
        """
        self.wait_element_is_visible(self.personal_btn_loc, '个人主页').click()

    def enter_message_page(self):
        """
        进入消息列表
        :return:
        """
        self.wait_element_is_visible(self.message_btn_loc, '消息').click()
        self.delay(1)
        text = self.wait_element_is_visible(self.delete_btn_loc, '删除').get_text()
        return text

    def delete_message(self):
        """
        删除消息
        :return:
        """
        self.wait_element_is_visible(self.delete_btn_loc, '删除').click()
        self.wait_element_is_visible(self.select_message_loc, '勾选消息').click()
        self.wait_element_is_visible(self.delete_btn_loc, '确认删除').click()
        self.delay(0.5)
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_basics_title_tv'):
                self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
                toast = self.get_toast_msg()
                return toast
            else:
                self.get_page_screenshot()
                self.logger.error('删除消息失败')
                raise e

    def enter_voucher_page(self):
        """
        进入代金券页面
        :return:
        """
        self.wait_element_is_visible(self.voucher_btn_loc, '代金券').click()
        text1 = self.wait_element_is_visible(self.not_used_loc, '待使用').get_text()
        text2 = self.wait_element_is_visible(self.used_btn_loc, '已使用').get_text()
        text3 = self.wait_element_is_visible(self.expired_btn_loc, '已过期').get_text()
        return text1, text2, text3

    def enter_vouchers_page2(self):
        """
        月卡进入代金券页面
        :return:
        """
        self.wait_element_is_visible(self.month_card_btn_loc, '小7月卡').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_month_game_vouchers_title'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
        v = random.choice(self.voucher)
        self.wait_element_is_visible(v, '代金券').click()

    def enter_month_card_payment(self):
        """
        进入月卡支付页面
        :return:
        """
        self.wait_element_is_visible(self.month_card_btn_loc, '小7月卡').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_month_game_vouchers_title'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("已开通")'):
            self.wait_element_is_visible(self.buy_or_renew, '续费').click()
            self.delay(2)
            self.swipe_by_direction('up', action='向上滑动', duration=1000, distance=500)
        else:
            self.wait_element_is_visible(self.month_btn_loc, '月卡').click()
            self.wait_element_is_visible(self.buy_or_renew, '购买').click()

    def enter_recharge_page(self):
        """
        进入充值页面
        :return:
        """
        self.wait_element_is_visible(self.balance_btn_loc, '余额').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("2,000")', 30):
            self.logger.info('充值页面正常')
        else:
            self.get_page_screenshot()
            self.logger.info('充值页面异常')

    def enter_month_card_page(self):
        """
        进入月卡页面
        :return:
        """
        self.wait_element_is_visible(self.month_card_btn_loc, '小7月卡').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_month_game_vouchers_title'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()

    def enter_service_page(self):
        """
        进入联系客服页面
        :return:
        """
        try:
            self.wait_element_is_visible(self.service_btn_loc, '客服').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/editTextMessage', 30):
                text = self.wait_element_is_visible(self.input_btn_loc, '获取控件文本').get_text()
                self.return_once()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('联系客服页面异常')
                return None
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def close_service_float(self):
        """
        关闭联系客服悬浮球
        :return:
        """
        max_attempts = 3  # 最大尝试次数
        attempts = 0
        while attempts < max_attempts:
            try:
                if self.wait(MobileBy.XPATH, '/hierarchy/android.widget.RelativeLayout/android.widget.RelativeLayout/android.widget.FrameLayout'):
                    self.wait_element_is_visible(self.service_btn_loc, '联系客服').click()
                    self.return_once()
                else:
                    self.return_home()
                    break
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error('关闭联系客服悬浮球失败')
                attempts += 1
                if attempts >= max_attempts:
                    raise e

    def enter_download_page(self):
        """
        进入下载管理
        :return:
        """
        self.wait_element_is_visible(self.download_management_btn_loc, '下载管理').click()

    def enter_played_page(self):
        """
        进入我玩过的页面
        :return:
        """
        self.wait_element_is_visible(self.played_btn_loc, '我玩过的').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("两周内")'):
            self.wait_element_is_visible(self.two_weeks_loc, '两周内').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/mine_download_helper_tv").instance(0)', 5):
            try:
                text = self.wait_element_is_visible(self.download_btn_loc, '下载/打开').get_text()
                return text
            except Exception as e:
                self.get_page_screenshot()
                raise e
        else:
            self.get_page_screenshot()
            self.logger.error('我玩过的页面加载异常')
            return None

    def reserve_game(self):
        """
        预约游戏
        :return:
        """
        self.wait_element_is_visible(self.reserve_btn_loc, '预约的').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/common_no_data_to_next_tv'):
            self.wait_element_is_visible(self.go_reserve_loc, '去预约').click()
            self.wait_element_is_visible(self.first_reserve_btn_loc, '预约').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("日历提醒")'):
                self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("小7手游需获取如下权限")'):
                self.wait_element_is_visible(self.get_permission_loc, '一键获取').click()
                self.system_allow_permission()
            self.wait_element_is_visible(self.mine_btn_loc, '我的').click()
            self.wait_element_is_visible(self.reserve_btn_loc, '预约的').click()
        else:
            self.logger.info('存在预约游戏')
        text = self.wait_element_is_visible(self.not_online_loc, '未上线').get_text()
        return text

    def cancel_reserve(self):
        """
        取消预约
        :return:
        """
        self.wait_element_is_visible(self.cancel_reserve_loc, '取消预约').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_basics_ensure_tv'):
            self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
        text = self.wait_element_is_visible(self.go_reserve_loc, '去预约').get_text()
        return text

    def enter_cloud_onhook_page(self):
        """
        进入云挂机卡片
        :return:
        """
        self.wait_element_is_visible(self.cloud_onhook_loc, '云挂机').click()
        self.delay(1)

    def enter_cloud_onhook_payment(self):
        """
        进入云挂机购买页面
        :return:
        """
        self.wait_element_is_visible(self.cloud_onhook_loc, '云挂机').click()
        self.delay(1)
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/fragment_cloud_on_hook_purchase_device_tv'):
            self.wait_element_is_visible(self.cloud_buy_loc, '购买设备').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/no_support_cloud_game_title_tv'):
                self.wait_element_is_visible(self.go_buy_loc, '前往购买').click()
                self.wait_element_is_visible(self.month_card_loc, '月卡').click()
        elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/fragment_cloud_on_hook_purchase_device_ll'):
            self.wait_element_is_visible(self.cloud_renew_loc, '续费').click()
            self.wait_element_is_visible(self.month_card_loc, '月卡').click()
        else:
            self.get_page_screenshot()
            self.logger.info('云挂机支付页面异常')

    def enter_fast_play_page(self):
        """
        进入快玩卡片页
        :return:
        """
        self.wait_element_is_visible(self.double_open_loc, '双开').click()

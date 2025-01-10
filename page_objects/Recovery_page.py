# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: Recovery_page.py
# @Author: Test-hejunrong
# @Time: 2023/10/17 19:05

from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class RecoveryPage(AppBasePage):
    name = '回收页面'

    # 购买按钮
    purchase_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_home_purchase_layout')

    # 回收按钮
    recovery_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_home_recycle_layout')

    # 出售按钮
    sell_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_home_sell_layout')

    # 开局号按钮
    init_account_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_home_init_account_layout')

    # 记录按钮
    record_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_home_record_layout')

    # 搜索游戏框
    search_game = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 角色信息列表
    role_list = (MobileBy.ID, 'com.smwl.x7market:id/item_choice_sellgame_top_rl')

    # 角色详情页
    role_details = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/item_frag_deal_buyaccount_tv_describe"])[1]')

    # 角色详情页滑动文本
    role_swipe_text = (MobileBy.ID, 'com.smwl.x7market:id/ll_next_hint')

    # 分享按钮
    share_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="分享"]')

    # 角色购买
    role_buy_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/roledetail_btn_buy')

    # 已阅读买家须知
    already_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_shouchong_iv')

    # 购买(小号)
    s_buy_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_deal_notices_btn_ensure')

    # 继续购买
    continue_buy_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    # 开局号详情页
    init_account_details = (MobileBy.XPATH, '(//android.view.ViewGroup[@resource-id="com.smwl.x7market:id/root_cl"])[1]')

    # 选择游戏区服
    choose_game_district = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/select_tv"])[1]')

    # 选择角色分类
    choose_role_sort = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/select_tv"])[2]')

    # 完成
    finish_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/classify_list_finish_tv')

    # 购买(开局号)
    i_buy_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/init_account_buy')

    # 我知道了
    know_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="我知道了"]')

    # 更多
    more_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_detail_more_iv')

    # 上架提醒
    list_remind_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="上架提醒"]')

    def enter_purchase_page(self):
        """
        进入购买页面
        :return:
        """
        self.wait_element_is_visible(self.purchase_btn_loc, '进入购买页面').click()

    def enter_recovery_page(self):
        """
        进入回收页面
        :return:
        """
        self.wait_element_is_visible(self.recovery_btn_loc, '进入回收页面').click()

    def enter_sell_page(self):
        """
        进入出售页面
        :return:
        """
        self.wait_element_is_visible(self.sell_btn_loc, '进入出售页面').click()

    def enter_init_account_page(self):
        """
        进入开局号页面
        :return:
        """
        self.wait_element_is_visible(self.init_account_loc, '进入开局号页面').click()

    def enter_record_page(self):
        """
        进入记录页面
        :return:
        """
        self.wait_element_is_visible(self.record_btn_loc, '进入记录页面').click()

    def enter_role_details(self, game_name):
        """
        进入角色详情页
        :param game_name:
        :return:
        """
        self.wait_element_is_visible(self.purchase_btn_loc, '购买').click()
        self.wait_element_is_visible(self.search_game, '搜索游戏').send_keys(game_name)
        self.wait_element_is_visible(self.search_btn_loc, '点击搜索').click()
        self.delay(3)
        self.wait_element_is_visible(self.role_list, '进入角色信息列表').click()
        self.wait_element_is_visible(self.role_details, '进入角色详情页').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/ll_next_hint', 2):
            self.wait_element_is_visible(self.role_swipe_text, '点击悬停文本').click()

    def enter_role_share(self):
        """
        进入角色详情页分享界面
        :return:
        """
        max_attempts = 3  # 最大尝试次数
        attempts = 0
        while attempts < max_attempts:
            try:
                if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="分享"]'):
                    self.wait_element_is_visible(self.share_btn_loc, '分享').click()
                    break
                else:
                    attempts += 1
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error('进入角色详情页分享界面失败')
                attempts += 1
                if attempts >= max_attempts:
                    raise e

    def enter_role_payment(self):
        """
        进入角色购买支付页
        :return:
        """
        self.wait_element_is_visible(self.role_buy_btn_loc, '角色购买').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_deal_notices_title'):
            self.wait_element_is_visible(self.s_buy_btn_loc, '购买').click()
            if self.get_toast_msg():
                self.wait_element_is_visible(self.already_btn_loc, '已阅读买家须知').click()
                self.wait_element_is_visible(self.s_buy_btn_loc, '购买').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn'):
                self.wait_element_is_visible(self.continue_buy_loc, '继续购买').click()
            self.logger.info('跳转支付页面正常')
        else:
            self.get_page_screenshot()
            self.logger.error('跳转支付页面异常')

    def enter_init_account_list(self, game_name):
        """
        进入开局号游戏列表页
        :param game_name:
        :return:
        """
        self.wait_element_is_visible(self.init_account_loc, '进入开局号页面').click()
        # 根据游戏名称进入指定游戏列表页
        self.swipe_to_capture_element(game_name)
        action = '进入{}开局号列表页'.format(game_name)
        loc = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(game_name))
        self.wait_element_is_visible(loc, action).click()
        # 关闭开局号列表页弹窗
        if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="开局号特殊说明"]'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
            self.click_remind_text()
        else:
            # 关闭开局号列表提醒文本
            self.click_remind_text()

    def enter_init_account_remind(self):
        """
        进入开局号上架提醒页面
        :return:
        """
        self.wait_element_is_visible(self.more_btn_loc, '更多').click()
        self.wait_element_is_visible(self.list_remind_loc, '上架提醒').click()

    def select_district_and_role(self, district, role):
        """
        筛选开局号区服和角色
        :param district: 区服
        :param role: 角色
        :return:
        """
        district_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(district))
        role_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(role))
        self.wait_element_is_visible(self.choose_game_district, '选择区服').click()
        self.wait_element_is_visible(district_loc, '选择指定区服').click()
        self.wait_element_is_visible(self.choose_role_sort, '选择角色分类').click()
        self.wait_element_is_visible(role_loc, '选择指定角色').click()
        self.wait_element_is_visible(self.finish_btn_loc, '完成').click()
        self.delay(2)

    def enter_init_account_details(self):
        """
        进入开局号详情页
        :return:
        """
        self.wait_element_is_visible(self.init_account_details, '进入开局号详情页').click()

    def enter_init_account_payment(self):
        """
        进入开局号支付页
        :return:
        """
        self.wait_element_is_visible(self.init_account_details, '进入开局号详情页').click()
        if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="开局号详情"]'):
            self.wait_element_is_visible(self.i_buy_btn_loc, '购买').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv'):
                self.wait_element_is_visible(self.continue_buy_loc, '继续购买').click()
                self.logger.info('跳转支付页面')
        else:
            self.get_page_screenshot()
            self.logger.error('跳转支付页面失败')

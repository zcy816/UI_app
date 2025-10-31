# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: init_account_page.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 12:28

import re
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.Trade_page import TradePage

class InitAccountPage(AppBasePage, BaseCase):
    name = '开局号功能'

    # 群聊公告
    im_notice_loc = (MobileBy.ID, 'com.smwl.x7market:id/toolbar_team_notice_iv')

    # 点击前往
    go_to_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_item_new_notice_click_goto_tv')

    # 我知道了
    know_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我知道了")')

    # 选择游戏区服
    choose_game_district = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/select_tv").instance(0)')

    # 底部游戏区服
    game_district_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/init_account_area_tv").instance(0)')

    # 选择角色分类
    choose_role_sort = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/select_tv").instance(1)')

    # 重置按钮
    reset_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/classify_list_reset_tv')
    reset_btn_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/choose_role_reset_tv')

    # 完成按钮
    finish_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/classify_list_finish_tv')

    # 返回按钮
    back_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_back_iv')
    back_btn_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/imageview_title_left')

    # 更多按钮
    more_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_detail_more_iv')

    # 规则说明
    rule_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/init_account_rule_explain_ll')

    # 规则内容
    rule_content_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/arena_rule_content").instance(0)')

    # 上架提醒
    list_remind_loc = (MobileBy.ID, 'com.smwl.x7market:id/init_account_shelf_remind_ll')

    # 添加提醒
    add_remind_loc = (MobileBy.ID, 'com.smwl.x7market:id/add_reminder_button_ll')

    # 上架提醒区服名称
    remind_district_name = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/server_name_tv").instance(0)')

    # 上架提醒角色名称
    remind_role_name = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/configs_show_name_tv").instance(0)')

    # 目标区服
    target_district_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("目标区服：").instance(0)')

    # 设置
    set_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/remind_set_tv").instance(0)')

    # 区服修改
    district_modify_loc = (MobileBy.ID, 'com.smwl.x7market:id/modify_shelf_remind_modify_server_tv')

    # 角色修改
    role_modify_loc = (MobileBy.ID, 'com.smwl.x7market:id/modify_shelf_remind_modify_role_tv')

    # 提交
    submit_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/choose_role_commit_tv')

    # 完成
    finish_modify_loc = (MobileBy.ID, 'com.smwl.x7market:id/modify_shelf_remind_finish_modify_tv')

    # 删除
    delete_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/modify_shelf_remind_delete_tv')

    # 新服首单
    new_server_text = (MobileBy.ID, 'com.smwl.x7market:id/init_account_first_deal_tag')

    # 立即领取/立即购买
    buy_now_loc = (MobileBy.ID, 'com.smwl.x7market:id/init_account_buy')

    # 开局号规则
    init_account_rule = (MobileBy.ID, 'com.smwl.x7market:id/select_init_account_rule_iv')

    # 确认购买
    confirm_buy_loc = (MobileBy.ID, 'com.smwl.x7market:id/consume_pay_confirm_pay_tv')

    # 支付密码输入框
    password_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/smallhao_alertdialog_tv_message')

    # 交易成功
    trade_success_text = (MobileBy.ID, 'com.smwl.x7market:id/smallhao_alertdialog_tv_message')
    trade_success_text2 = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("交易成功").instance(0)')

    # 导航栏交易
    trade_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("交易")')

    # 待支付
    no_pay_text = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("待支付").instance(0)')

    # 存在未支付订单,继续购买
    continue_buy_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    def notice_to_init(self):
        """
        群聊公告跳转开局号
        :return:
        """
        try:
            self.wait_element_is_visible(self.im_notice_loc, '群聊公告').click()
            self.wait_element_is_visible(self.go_to_loc, '跳转开局号').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_title_tv'):
                self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
            text1 = self.wait_element_is_visible(self.choose_game_district, '获取控件文本').get_text()
            text2 = self.wait_element_is_visible(self.choose_role_sort, '获取控件文本').get_text()
            return text1, text2
        except Exception as e:
            raise e

    def view_rule(self):
        """
        查看开局号规则说明
        :return:
        """
        try:
            self.wait_element_is_visible(self.more_btn_loc, '更多').click()
            self.wait_element_is_visible(self.rule_btn_loc, '规则说明').click()
            text = self.wait_element_is_visible(self.rule_content_loc, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc, '返回开局号列表').click()
            return text
        except Exception as e:
            raise e

    def enter_remind_page(self):
        """
        进入开局号上架提醒页面
        :return:
        """
        self.wait_element_is_visible(self.more_btn_loc, '更多').click()
        self.wait_element_is_visible(self.list_remind_loc, '上架提醒').click()

    def add_remind(self):
        """
        添加上架提醒
        :return:
        """
        try:
            self.wait_element_is_visible(self.add_remind_loc, '添加提醒').click()
            self.delay(1)
            district_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("极速").instance(0)')
            text1 = self.wait_element_is_visible(district_loc, '获取区服1').get_text()
            self.wait_element_is_visible(district_loc, '选择区服').click()
            self.delay(1)
            role_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("任意角色")')
            text2 = self.wait_element_is_visible(role_loc, '获取角色1').get_text()
            self.wait_element_is_visible(role_loc, '选择角色').click()
            self.delay(1)
            self.wait_element_is_visible(self.submit_btn_loc, '提交').click()
            text3 = self.wait_element_is_visible(self.remind_district_name, '获取区服2').get_text()
            text4 = self.wait_element_is_visible(self.remind_role_name, '获取角色2').get_text()
            return text1, text2, text3, text4
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def modify_remind(self):
        """
        修改上架提醒
        :return:
        """
        try:
            self.wait_element_is_visible(self.set_btn_loc, '设置').click()
            self.wait_element_is_visible(self.district_modify_loc, '修改区服').click()
            self.delay(1)
            district_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("极速").instance(1)')
            text1 = self.wait_element_is_visible(district_loc, '获取区服1').get_text()
            self.wait_element_is_visible(district_loc, '选择区服').click()
            self.delay(1)
            self.wait_element_is_visible(self.role_modify_loc, '修改角色').click()
            self.wait_element_is_visible(self.reset_btn_loc2, '重置角色').click()
            role_loc = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("古榕")')
            text2 = self.wait_element_is_visible(role_loc, '获取角色1').get_text()
            self.wait_element_is_visible(role_loc, '选择角色').click()
            self.wait_element_is_visible(self.submit_btn_loc, '提交').click()
            self.wait_element_is_visible(self.finish_modify_loc, '完成').click()
            self.delay(1)
            text3 = self.wait_element_is_visible(self.remind_district_name, '获取控件文本1').get_text()
            text4 = self.wait_element_is_visible(self.remind_role_name, '获取控件文本2').get_text()
            return text1, text2, text3, text4
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def delete_remind(self):
        """
        删除上架提醒
        :return:
        """
        max_attempts = 5  # 最大尝试次数
        attempts = 0
        while attempts < max_attempts:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/remind_set_tv").instance(0)'):
                self.wait_element_is_visible(self.set_btn_loc, '设置').click()
                self.wait_element_is_visible(self.delete_btn_loc, '删除').click()
                self.delay(1)
                attempts += 1
            else:
                self.wait_element_is_visible(self.back_btn_loc, '返回开局号列表').click()
                break

    def get_district(self):
        """
        获取区服
        :return:
        """
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("目标区服：")'):
                text = self.wait_element_is_visible(self.target_district_loc, '获取控件文本').get_text()
                num = "".join(re.findall(r"\d+", text))
                self.logger.info(f'最新区服为：{num}服')
                return num
            elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("区服：")'):
                text = self.wait_element_is_visible(self.choose_game_district, '下拉游戏区服').get_text()
                num = "".join(re.findall(r"\d+", text))
                self.logger.info(f'最新区服为：{num}服')
                return num
            else:
                self.get_page_screenshot()
                self.logger.error('未获取到区服')
            return None
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('获取新区服失败')
            raise e

    def select_district(self, district):
        """
        区服筛选
        :param district:
        :return:
        """
        try:
            self.wait_element_is_visible(self.choose_game_district, '下拉游戏区服').click()
            action = f'选择游戏区服：{district}'
            game_district = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{district}")')
            self.wait_element_is_visible(game_district, action).click()
            self.delay(2)
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/init_account_area_tv").instance(0)'):
                text1 = self.wait_element_is_visible(self.choose_game_district, '获取控件文本1').get_text()
                text2 = self.wait_element_is_visible(self.game_district_loc, '获取控件文本2').get_text()
                return text1, text2
            return None
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('区服筛选失败')
            raise e

    def select_role(self, role):
        """
        角色筛选
        :param role:
        :return:
        """
        try:
            self.wait_element_is_visible(self.choose_role_sort, '下拉角色分类').click()
            action = f'选择角色：{role}'
            game_role_loc = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{role}")')
            self.wait_element_is_visible(game_role_loc, action).click()
            self.delay(1)
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('角色筛选失败')
            raise e

    def role_finish(self):
        """
        角色筛选-点击完成
        :return:
        """
        try:
            self.wait_element_is_visible(self.finish_btn_loc, '完成').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/root_cl', 5):
                text = self.wait_element_is_visible(self.choose_role_sort, '获取控件文本').get_text()
                self.logger.info(f'角色筛选结果：{text}')
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('未获取到角色筛选结果')
                return None
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('角色筛选失败')
            raise e

    def not_optional_role(self):
        """
        角色筛选-点击不可选
        :return:
        toast:暂时没有同时满足这些分类的小号哦
        """
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.logger.error('未获取到toast')
            raise e
        finally:
            self.wait_element_is_visible(self.choose_role_sort, '收起筛选弹窗').click()
            self.delay(1)

    def role_reset(self):
        """
        角色重置
        :return:
        """
        try:
            self.wait_element_is_visible(self.reset_btn_loc, '重置').click()
            self.delay(1)
            self.wait_element_is_visible(self.finish_btn_loc, '完成').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/root_cl', 5):
                text = self.wait_element_is_visible(self.choose_role_sort, '获取控件文本').get_text()
                self.logger.info(f'角色筛选结果：{text}')
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('未获取到角色筛选结果')
                return None
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('角色重置失败')
            raise e

    def enter_init_details(self, price=None):
        """
        进入开局号详情页
        :return:
        """
        try:
            if price == 0:
                init_account = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/trumpet_sell_amount_tv").instance(0)')
            else:
                init_account = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/trumpet_amount_tv").instance(0)')
            self.wait_element_is_visible(init_account, '进入开局号详情页').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/init_account_first_deal_tag'):
                text1 = self.wait_element_is_visible(self.new_server_text, '获取控件文本').get_text()
            else:
                text1 = '非新服首单'
            text2 = self.wait_element_is_visible(self.buy_now_loc, '获取控件文本').get_text()
            return text1, text2
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('未进入开局号详情页')
            raise e

    def free_init_account(self):
        """
        领取免费开局号
        :return:
        """
        self.wait_element_is_visible(self.buy_now_loc, '立即领取').click()
        self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').click()
        try:
            if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                self.wait_element_is_visible(self.init_account_rule, '勾选《开局号规则》').click()
                self.wait_element_is_visible(self.confirm_buy_loc, '确认购买').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/smallhao_alertdialog_tv_title'):
                self.wait_element_is_visible(self.password_input_loc, '输入支付密码').send_keys('123123')
            text1 = self.wait_element_is_visible(self.trade_success_text, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc2, '返回交易记录').click()
            text2 = self.wait_element_is_visible(self.trade_success_text2, '获取控件文本').get_text()
            return text1, text2
        except Exception as e:
            raise e

    def buy_init_account(self):
        """
        购买开局号
        :return:
        """
        self.wait_element_is_visible(self.buy_now_loc, '立即购买').click()
        try:
            # 存在待支付订单
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv'):
                text = self.wait_element_is_visible(self.continue_buy_loc, '获取控件文本').get_text()
                self.wait_element_is_visible(self.continue_buy_loc, '继续购买').click()
                self.logger.info('存在未支付订单')
            else:
                text = '首次购买'
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('购买开局号异常')
            raise e

    def view_payment_order(self):
        """
        待支付订单
        :return:
        """
        try:
            self.return_home()
            self.wait_element_is_visible(self.trade_btn_loc, '导航到交易').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_basics_title_tv'):
                self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
            tp = TradePage(self.driver, self.udid)
            tp.view_buy_record()
            self.delay(1)
            text = self.wait_element_is_visible(self.no_pay_text, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('查看待支付订单异常')
            raise e

    def payment_remind(self):
        """
        未完成支付提醒弹窗
        :return:
        """
        try:
            self.wait_element_is_visible(self.buy_now_loc, '立即购买').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv'):
                text = self.wait_element_is_visible(self.continue_buy_loc, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('未获取到支付提醒')
                return None
        except Exception as e:
            raise e

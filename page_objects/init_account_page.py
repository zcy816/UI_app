# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: init_account_page.py
# @Author: Test-hejunrong
# @Time: 2023/11/6 12:28

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.payment_page import PaymentPage


class InitAccountPage(AppBasePage, BaseCase):
    name = '开局号'

    # 选择游戏区服
    choose_game_district = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/select_tv"])[1]')

    # 底部游戏区服
    game_district_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/init_account_area_tv"])[1]')

    # 选择角色分类
    choose_role_sort = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/select_tv"])[2]')

    # 底部角色标题
    role_title_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/init_account_roles_tv"])[1]')

    # 重置
    reset_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/classify_list_reset_tv')
    reset_btn_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/choose_role_reset_tv')

    # 完成
    finish_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/classify_list_finish_tv')

    # 返回
    back_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_back_iv')

    # 更多
    more_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_detail_more_iv')

    # 规则说明
    rule_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="规则说明"]')
    rule_payment_loc = (MobileBy.ID, 'com.smwl.x7market:id/init_account_rule_tv')

    # 规则内容
    rule_content_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/arena_rule_content"])[1]')

    # 开局号详情页
    init_account_details = (MobileBy.XPATH, '(//android.view.ViewGroup[@resource-id="com.smwl.x7market:id/root_cl"])[1]')

    # 立即购买
    buy_now_loc = (MobileBy.ID, 'com.smwl.x7market:id/init_account_buy')

    # 回收按钮
    recovery_loc = (MobileBy.XPATH, '//android.widget.TextView[@resource-id="com.smwl.x7market:id/tab_name_tv" and @text="回收"]')

    # 购买记录
    record_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_home_record_layout')

    # 待支付
    pending_payment_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/item_mydeal_alreadybuy_tv_state"])[1]')

    # 未完成订单提醒
    recovery_remind_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_content_tv')

    # 添加提醒
    add_remind_loc = (MobileBy.ID, 'com.smwl.x7market:id/add_reminder_button_ll')

    # 提交
    submit_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/choose_role_commit_tv')

    # 角色名称
    role_name_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/configs_show_name_tv"])[1]')

    # 区服名称
    district_name_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/server_name_tv"])[1]')

    # 设置
    set_btn_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/remind_set_tv"])[1]')

    # 区服修改
    district_modify_loc = (MobileBy.ID, 'com.smwl.x7market:id/modify_shelf_remind_modify_server_tv')

    # 角色修改
    role_modify_loc = (MobileBy.ID, 'com.smwl.x7market:id/modify_shelf_remind_modify_role_tv')

    # 关闭
    close_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/modify_shelf_remind_close_iv')

    # 提交
    submit_modify_loc = (MobileBy.ID, 'com.smwl.x7market:id/choose_role_commit_tv')

    # 完成
    finish_modify_loc = (MobileBy.ID, 'com.smwl.x7market:id/modify_shelf_remind_finish_modify_tv')

    # 删除
    delete_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/modify_shelf_remind_delete_tv')

    # 删除提醒内容
    delete_remind_content = (MobileBy.XPATH, '//android.widget.TextView[@text="您还没有添加上架提醒"]')

    # 群聊公告
    im_notice_loc = (MobileBy.ID, 'com.smwl.x7market:id/toolbar_team_notice_iv')

    # 点击前往
    go_to_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_item_new_notice_click_goto_tv')

    # 我知道了
    know_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_sign_rule_cancel_tv')

    # 开局号标题
    init_title_loc = (MobileBy.ID,'com.smwl.x7market:id/myView_title_topTitle_tv')

    def view_default(self):
        """
        查看默认区服和默认角色
        :return:
        """
        try:
            text1 = self.wait_element_is_visible(self.choose_game_district, '获取控件文本').get_text()
            text2 = self.wait_element_is_visible(self.choose_role_sort, '获取控件文本').get_text()
            return text1, text2
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('查看默认区服和默认角色失败')
            raise e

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

    def select_district(self, district):
        """
        区服筛选
        :param district:
        :return:
        """
        try:
            action = '选择游戏区服：{}'.format(district)
            game_district = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(district))
            self.wait_element_is_visible(self.choose_game_district, '下拉游戏区服').click()
            self.wait_element_is_visible(game_district, action).click()
            self.delay(2)
            text1 = self.wait_element_is_visible(self.choose_game_district, '获取控件文本1').get_text()
            text2 = self.wait_element_is_visible(self.game_district_loc, '获取控件文本2').get_text()
            return text1, text2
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
            action = '选择角色：{}'.format(role)
            game_role_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(role))
            self.wait_element_is_visible(self.choose_role_sort, '下拉角色分类').click()
            self.delay(1)
            self.wait_element_is_visible(game_role_loc, action).click()
            self.delay(2)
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
            self.delay(2)
            text = self.wait_element_is_visible(self.choose_role_sort, '获取控件文本').get_text()
            return text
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
            toast = self.get_toast_text()
            return toast
        except Exception as e:
            self.logger.error('未获取到toast')
            raise e
        finally:
            self.wait_element_is_visible(self.choose_role_sort, '收起筛选弹窗').click()
            self.delay(1)

    def role_extra(self):
        """
        角色重置-点击弹窗外
        :return:
        """
        try:
            self.wait_element_is_visible(self.reset_btn_loc, '重置').click()
            self.delay(1)
            self.click_coordinates(500, 2000)
            self.delay(2)
            text = self.wait_element_is_visible(self.choose_role_sort, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def role_reset(self):
        """
        角色重置-点击完成
        :return:
        """
        try:
            self.wait_element_is_visible(self.reset_btn_loc, '重置').click()
            self.delay(1)
            self.wait_element_is_visible(self.finish_btn_loc, '完成').click()
            self.delay(2)
            text = self.wait_element_is_visible(self.choose_role_sort, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('角色重置失败')
            raise e

    def add_remind(self, district, role):
        """
        添加上架提醒
        :param district:
        :param role:
        :return:
        """
        try:
            district_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(district))
            role_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(role))
            self.wait_element_is_visible(self.add_remind_loc, '添加提醒').click()
            self.delay(1)
            self.wait_element_is_visible(district_loc, '选择区服').click()
            self.delay(1)
            self.wait_element_is_visible(role_loc, '选择角色').click()
            self.delay(1)
            self.wait_element_is_visible(self.submit_btn_loc, '提交').click()
            text1 = self.wait_element_is_visible(self.role_name_loc, '获取控件文本1').get_text()
            text2 = self.wait_element_is_visible(self.district_name_loc, '获取控件文本2').get_text()
            return text1, text2
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def modify_remind(self, district, role):
        """
        修改上架提醒
        :param district:
        :param role:
        :return:
        """
        try:
            district_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(district))
            role_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(role))
            self.wait_element_is_visible(self.set_btn_loc, '设置').click()
            self.wait_element_is_visible(self.district_modify_loc, '修改区服').click()
            self.wait_element_is_visible(district_loc, '选择区服').click()
            self.wait_element_is_visible(self.role_modify_loc, '修改角色').click()
            self.wait_element_is_visible(self.reset_btn_loc2, '重置角色').click()
            self.wait_element_is_visible(role_loc, '选择角色').click()
            self.wait_element_is_visible(self.submit_modify_loc, '提交').click()
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def close_modify_remind(self):
        """
        关闭修改
        :return:
        """
        try:
            self.wait_element_is_visible(self.close_btn_loc, '关闭').click()
            self.delay(1)
            text1 = self.wait_element_is_visible(self.role_name_loc, '获取控件文本1').get_text()
            text2 = self.wait_element_is_visible(self.district_name_loc, '获取控件文本2').get_text()
            return text1, text2
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def finish_modify_remind(self):
        """
        完成修改
        :return:
        """
        try:
            self.wait_element_is_visible(self.finish_modify_loc, '完成').click()
            self.delay(1)
            text1 = self.wait_element_is_visible(self.role_name_loc, '获取控件文本1').get_text()
            text2 = self.wait_element_is_visible(self.district_name_loc, '获取控件文本2').get_text()
            return text1, text2
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def delete_remind(self):
        """
        删除上架提醒
        :return:
        """
        try:
            self.wait_element_is_visible(self.set_btn_loc, '设置').click()
            self.wait_element_is_visible(self.delete_btn_loc, '删除').click()
            self.delay(1)
            text = self.wait_element_is_visible(self.delete_remind_content, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc, '返回开局号列表').click()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def view_rule(self):
        """
        右上角规则说明
        :return:
        """
        try:
            self.wait_element_is_visible(self.more_btn_loc, '更多').click()
            self.wait_element_is_visible(self.rule_btn_loc, '规则说明').click()
            text1 = self.wait_element_is_visible(self.rule_content_loc, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc, '返回开局号列表').click()
            if not self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_title_tv'):
                text2 = self.wait_element_is_visible(self.choose_role_sort, '获取控件文本').get_text()
                return text1, text2
            else:
                self.get_page_screenshot()
                self.logger.error('弹出开局号特殊说明弹窗')
        except Exception as e:
            raise e

    def view_role_details(self):
        """
        查看开局号详情内容
        :return:
        """
        try:
            self.wait_element_is_visible(self.init_account_details, '进入开局号详情页').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/icon_init_account_iv') and \
                    self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_name_rent_tv') and \
                    self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_area_info_tv') and \
                    self.wait(MobileBy.ID, 'com.smwl.x7market:id/x7_init_account_price') and \
                    self.wait(MobileBy.ID, 'com.smwl.x7market:id/init_account_role_desc') and \
                    self.wait(MobileBy.ID, 'com.smwl.x7market:id/riv_role_detail') and \
                    self.wait(MobileBy.ID, 'com.smwl.x7market:id/init_account_publish_date'):
                self.logger.info('开局号详情页数据展示正常')
                return True
            else:
                self.get_page_screenshot()
                self.logger.error('开局号详情页数据展示异常')
                return False
        except Exception as e:
            self.logger.error('未进入开局号详情页')
            raise e

    def view_payment_rule(self):
        """
        支付页面规则说明
        :return:
        """
        try:
            self.wait_element_is_visible(self.rule_payment_loc, '规则说明').click()
            text = self.wait_element_is_visible(self.rule_content_loc, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc, '返回支付收银台').click()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def payment_order(self):
        """
        待支付订单
        :return:
        """
        try:
            pm = PaymentPage(self.driver)
            pm.init_purchase()
            # 清除第三方支付进程
            self.clear_payment_process()
            self.delay(1)
            # 重启APP
            self.restart_app()
            self.wait_element_is_visible(self.recovery_loc, '导航到回收').click()
            self.wait_element_is_visible(self.record_btn_loc, '进入购买记录页面').click()
            text = self.wait_element_is_visible(self.pending_payment_loc, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc, '返回导航栏').click()
            return text
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def payment_remind(self):
        """
        未完成支付提醒弹窗
        :return:
        """
        try:
            self.wait_element_is_visible(self.buy_now_loc, '立即购买').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv'):
                text = self.wait_element_is_visible(self.recovery_remind_loc, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('未获取到支付提醒')
        except Exception as e:
            raise e

# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: Trade_page.py
# @Author: Test-hejunrong
# @Time: 2023/10/17 19:05

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage

class TradePage(AppBasePage, BaseCase):
    name = '交易系统'

    # 购买页面
    buy_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("购买").instance(0)')

    # 出售页面
    sell_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("出售").instance(0)')

    # 收藏页面
    collection_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("收藏")')

    # 记录页面
    record_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("记录")')

    # 记录-购买
    record_buy_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("购买").instance(1)')

    # 记录-出售
    record_sell_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("出售").instance(1)')

    # 记录-求购
    record_ask_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("求购")')

    # 搜索icon
    search_icon = (MobileBy.ID, 'com.smwl.x7market:id/upper_layer_iv')

    # 搜索游戏框
    search_game = (MobileBy.ID, 'com.smwl.x7market:id/search_bar_search_et')
    search_game2 = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/search_bar_search_tv')
    search_btn_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 规则按钮
    rule_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/frag_deal_rule_iv')

    # 平台交易规则
    trade_role_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("平台交易规则")')

    # 返回按钮
    back_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/imageview_title_left')
    back_btn_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/act_deal_message_center_back_iv')
    back_btn_loc3 = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_back_iv')

    # 不可出售小号提示
    limited_sell_role_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("不可出售小号")')

    # 帐号交易违规
    forbid_sell_role_loc = (MobileBy.ID, 'com.smwl.x7market:id/forbid_title_tv')

    # 交易消息
    trade_message_loc = (MobileBy.ID, 'com.smwl.x7market:id/frag_deal_group_iv')

    # 消息通知
    message_notice_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("消息通知")')

    # 暂无消息
    no_message_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("暂无私聊消息")')
    no_message_loc2 = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("暂无交易消息")')

    # 成交记录
    transaction_record_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("成交记录")')

    # 游戏充值金额
    recharge_amount_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("游戏充值：").instance(0)')

    # 筛选按钮
    filter_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_option_select_tv')

    # 最低价格
    minimum_price_loc = (MobileBy.ID, 'com.smwl.x7market:id/filter_price_range_minimum_price_et')

    # 重置按钮
    reset_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("重置")')

    # 确认筛选
    confirm_filter_loc = (MobileBy.ID, 'com.smwl.x7market:id/detail_filter_confirm_tv')

    # 求购小号
    ask_buy_loc = (MobileBy.ID, 'com.smwl.x7market:id/trade_buy_askBuy_tv')

    # 发起求购
    start_ask_buy = (MobileBy.ID, 'com.smwl.x7market:id/deal_ask_buy_confirm_btn_tv')

    # 我知道了
    know_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_basics_ensure_tv')

    # 求购中
    asking_text_loc = (MobileBy.ID, 'com.smwl.x7market:id/item_myDeal_askBuy_askBuyState_tv')

    # 更多
    more_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/item_myDeal_askBuy_more_iv')
    more_btn_loc2 = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/item_mydeal_shoucang_more_iv").instance(0)')

    # 撤销
    cancel_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("撤销")')

    # 不设置按钮
    no_set_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("不设置")')

    # 选择角色
    select_role = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/deal_account_fixed_info_ll").instance(0)')

    # 收藏/取消收藏按钮
    collection_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_collect_iv')

    # 收藏加载文本
    collection_text_loc = (MobileBy.ID, 'com.smwl.x7market:id/xlistview_footer_hint_textview')

    # 取消收藏
    cancel_collection_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("取消收藏")')

    # 分享按钮
    share_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_share_iv')

    # 立即购买
    buy_now_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_bottom_state_tv')

    # 已阅读,确认购买
    confirm_buy_loc = (MobileBy.ID, 'com.smwl.x7market:id/deal_buyer_notice_confirm_buy_tv')

    # 待支付
    no_pay_text = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("待支付")')

    # 存在未支付订单,继续购买
    continue_buy_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    # 确认购买
    confirm_buy_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/consume_pay_confirm_pay_tv')

    def enter_buy_page(self):
        """
        进入购买页面
        :return:
        """
        self.wait_element_is_visible(self.buy_column_loc, '进入购买页面').click()
        self.swipe_by_direction('down', action='向下滑动', duration=1000, distance=500)
        self.delay(1)
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/trade_buy_empty_tv'):
            self.search_role_buy('斗罗大陆：武魂觉醒-极速版')

    def enter_sell_page(self):
        """
        进入出售页面
        :return:
        """
        self.wait_element_is_visible(self.sell_column_loc, '进入出售页面').click()
        self.swipe_by_direction('down', action='向下滑动', duration=1000, distance=500)
        self.delay(1)

    def enter_collection_page(self):
        """
        进入收藏页面
        :return:
        """
        self.wait_element_is_visible(self.collection_column_loc, '进入收藏页面').click()
        self.swipe_by_direction('down', action='向下滑动', duration=1000, distance=500)
        self.delay(1)

    def view_buy_record(self):
        """
        查看记录-购买
        :return:
        """
        self.wait_element_is_visible(self.record_column_loc, '进入记录页面').click()
        self.wait_element_is_visible(self.record_buy_loc, '记录-购买').click()
        self.swipe_by_direction('down', action='向下滑动', duration=1000, distance=500)
        self.delay(1)

    def view_sell_record(self):
        """
        查看记录-出售
        :return:
        """
        self.wait_element_is_visible(self.record_column_loc, '进入记录页面').click()
        self.wait_element_is_visible(self.record_sell_loc, '记录-出售').click()
        self.swipe_by_direction('down', action='向下滑动', duration=1000, distance=500)
        self.delay(1)

    def view_ask_record(self):
        """
        查看记录-求购
        :return:
        """
        self.wait_element_is_visible(self.record_column_loc, '进入记录页面').click()
        self.wait_element_is_visible(self.record_ask_loc, '记录-求购').click()
        self.swipe_by_direction('down', action='向下滑动', duration=1000, distance=500)
        self.delay(1)

    def check_record(self):
        """
        检测记录是否正常展示
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/root_cl') or self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.ImageView").instance(1)'):
            self.logger.info('记录正常展示')
            return True
        else:
            self.get_page_screenshot()
            self.logger.error('记录展示异常')
            return False

    def search_role_buy(self, game_name):
        """
        购买页面搜索角色列表
        :param game_name:
        :return:
        """
        try:
            self.wait_element_is_visible(self.search_icon, '搜索icon').click()
            self.wait_element_is_visible(self.search_game, '搜索框').send_keys(game_name)
            self.wait_element_is_visible(self.search_btn_loc, '搜索').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}")', 10):
                search_result = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}").instance(1)')
                self.wait_element_is_visible(search_result, '搜索结果').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/item_frag_deal_buyaccount_image_ll', 10):
                    self.logger.info('搜索游戏角色正常')
                else:
                    self.get_page_screenshot()
                    self.logger.error('搜索游戏角色异常')
            else:
                self.get_page_screenshot()
                self.logger.error('没有搜索出对应游戏')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('搜索游戏角色异常')
            raise e

    def check_sell_role(self):
        """
        检测出售页面是否有小号展示
        :return:
        """
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("您无任何可出售的小号")'):
            text = '帐号无出售小号'
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('出售页面无小号展示异常')
            return None

    def check_limited_sell_role(self):
        """
        查看限制出售小号
        :return:
        """
        try:
            self.wait_element_is_visible(self.limited_sell_role_loc, '不可出售小号').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR,'new UiSelector().textContains("不可出售原因")'):
                self.wait_element_is_visible(self.back_btn_loc3, '返回').click()
                return True
            else:
                self.get_page_screenshot()
                self.logger.error('查看限制出售小号异常')
                self.wait_element_is_visible(self.back_btn_loc3, '返回').click()
                return False
        except Exception as e:
            raise e

    def check_forbid_trade_role(self):
        """
        查看禁止购买/出售小号
        :return:
        """
        try:
            if self.wait(MobileBy.ID,'com.smwl.x7market:id/forbid_iv'):
                text = self.wait_element_is_visible(self.forbid_sell_role_loc, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('查看禁止出售小号异常')
                return None
        except Exception as e:
            raise e

    def check_forbid_buy_role(self):
        """
        查看禁止购买小号
        :return:
        """
        try:
            if self.wait(MobileBy.ID,'com.smwl.x7market:id/forbid_iv'):
                text = self.wait_element_is_visible(self.forbid_sell_role_loc, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('查看禁止出售小号异常')
                return None
        except Exception as e:
            raise e

    def search_role_trade(self, game_name):
        """
        出售页面搜索角色列表
        :param game_name:
        :return:
        """
        try:
            self.wait_element_is_visible(self.search_icon, '搜索icon').click()
            self.wait_element_is_visible(self.search_game2, '搜索框').send_keys(game_name)
            self.wait_element_is_visible(self.search_btn_loc2, '搜索').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("出售")', 10):
                text = '搜索正常'
                return text
            elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().textContains("什么都没找到")', 10):
                text = '搜索正常'
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('搜索游戏角色异常')
        except Exception as e:
            raise e

    def view_role_rule(self):
        """
        查看平台交易规则
        :return:
        """
        self.wait_element_is_visible(self.rule_btn_loc, '查看规则').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("购买")', 10) or self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("出售")', 10):
            text = self.wait_element_is_visible(self.trade_role_loc, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc, '返回').click()
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('查看交易规则异常')
            return None

    def view_transaction_records(self):
        """
        查看成交记录
        :return:
        """
        self.wait_element_is_visible(self.transaction_record_loc, '成交记录').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/transaction_game_icon_iv").instance(0)'):
            text = self.wait_element_is_visible(self.recharge_amount_loc, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc3, '返回').click()
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('查看成交记录异常')
            self.wait_element_is_visible(self.back_btn_loc3, '返回').click()
            return None

    def view_trade_message(self):
        """
        查看交易消息
        :return:
        """
        self.wait_element_is_visible(self.trade_message_loc, '交易消息中心').click()
        self.wait_element_is_visible(self.message_notice_loc, '消息通知').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("暂无私聊消息")'):
            text = self.wait_element_is_visible(self.no_message_loc, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc2, '返回').click()
            return text
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("暂无交易消息")'):
            text = self.wait_element_is_visible(self.no_message_loc2, '获取控件文本').get_text()
            self.wait_element_is_visible(self.back_btn_loc2, '返回').click()
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('查看成交记录异常')
            return None

    def filter_role(self):
        """
        小号筛选
        :return:
        """
        self.wait_element_is_visible(self.filter_btn_loc, '进入筛选页面').click()
        self.delay(0.5)
        self.wait_element_is_visible(self.minimum_price_loc, '输入最低价格').send_keys(8888)
        self.wait_element_is_visible(self.confirm_filter_loc, '确认筛选').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/deal_option_select_count_tv'):
            text = '小号筛选正常'
            return text
        else:
            self.get_page_screenshot()
            text = '小号筛选异常'
            return text

    def clear_filter(self):
        """
        重置筛选
        :return:
        """
        self.wait_element_is_visible(self.filter_btn_loc, '进入筛选页面').click()
        self.delay(1)
        self.wait_element_is_visible(self.reset_btn_loc, '重置').click()
        self.delay(3)

    def ask_buy_role(self):
        """
        求购小号
        :return:
        """
        self.wait_element_is_visible(self.ask_buy_loc, '求购小号').click()
        try:
            text = self.get_toast_msg()
            return text
        except Exception:
            self.wait_element_is_visible(self.start_ask_buy, '发起求购').click()
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
            self.view_ask_record()
            text = self.wait_element_is_visible(self.asking_text_loc, '获取控件文本').get_text()
            return text

    def cancel_ask_buy(self):
        """
        取消求购
        :return:
        """
        try:
            self.wait_element_is_visible(self.more_btn_loc, '更多').click()
            self.wait_element_is_visible(self.cancel_btn_loc, '撤销').click()
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('取消求购异常')
            raise e

    def enter_role_details(self):
        """
        进入角色详情页
        :return:
        """
        self.wait_element_is_visible(self.select_role, '进入角色详情页').click()
        self.delay(2)
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/include'):
            self.logger.info('进入角色详情页正常')
        else:
            self.get_page_screenshot()
            self.logger.error('进入角色详情页异常')

    def collect_role(self):
        """
        收藏小号
        :return:
        """
        self.wait_element_is_visible(self.collection_btn_loc, '收藏').click()
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("不设置")'):
                self.wait_element_is_visible(self.no_set_btn_loc, '不设置').click()
            self.wait_element_is_visible(self.back_btn_loc, '返回').click()
            self.enter_collection_page()
            text = self.wait_element_is_visible(self.collection_text_loc, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('进入角色详情页异常')
            raise e

    def cancel_collect_role(self):
        max_attempts = 5
        for attempt in range(max_attempts):
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/item_mydeal_shoucang_more_iv").instance(0)'):
                try:
                    self.wait_element_is_visible(self.more_btn_loc2, '更多').click()
                    self.wait_element_is_visible(self.cancel_collection_loc, '取消收藏').click()
                    self.delay(1)
                    break
                except Exception as e:
                    self.get_page_screenshot()
                    self.logger.error(f'第{attempt + 1}次尝试取消收藏异常: {str(e)}')
            else:
                self.logger.warning(f'第{attempt + 1}次未找到收藏按钮')
            self.delay(1)

    def share_role(self):
        """
        分享角色
        :return:
        """
        max_attempts = 3  # 最大尝试次数
        attempts = 0
        while attempts < max_attempts:
            try:
                self.wait_element_is_visible(self.share_btn_loc, '分享').click()
                if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("复制链接")', 5):
                    break
                else:
                    attempts += 1
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error('进入角色详情页分享界面失败')
                attempts += 1
                if attempts >= max_attempts:
                    raise e

    def buy_role(self):
        """
        购买角色
        :return:
        """
        self.wait_element_is_visible(self.buy_now_loc, '立即购买').click()
        try:
            # 买家须知
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/deal_buyer_notice_title_tv'):
                self.delay(6)
                self.wait_element_is_visible(self.confirm_buy_loc, '已阅读,确认购买').click()
            # 存在待支付订单
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_title_tv'):
                text = self.wait_element_is_visible(self.continue_buy_btn_loc, '获取控件文本').get_text()
                self.wait_element_is_visible(self.continue_buy_btn_loc, '继续购买').click()
                self.logger.info('存在未支付订单')
            else:
                text = '首次购买'
            # 游戏须知
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_basics_title_tv'):
                self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('购买角色异常')
            raise e

    def view_payment_order(self):
        """
        查看待支付订单
        :return:
        """
        try:
            self.enter_buy_page()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/not_pay_order_icon_tv'):
                self.view_buy_record()
                text = self.wait_element_is_visible(self.no_pay_text, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('订单状态异常')
                return None
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('查看待支付订单异常')
            raise e

    def sell_role(self):
        """
        出售角色
        :return:
        """
        self.wait_element_is_visible(self.buy_now_loc, '立即出售').click()
        try:
            # 卖家须知
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/deal_seller_notice_title_tv'):
                self.delay(6)
                self.wait_element_is_visible(self.confirm_buy_loc, '已阅读,确认出售').click()
            return True
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('出售角色异常')
            raise e

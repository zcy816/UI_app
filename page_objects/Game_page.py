# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/13 10:23
# Author:xiaobin
# File:Game_page.py
# Software:PyCharm

from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from appium.webdriver.common.mobileby import MobileBy


class GamePage(AppBasePage, BaseCase):
    name = 'APP首页'

    # 推荐分栏
    recommend_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="推荐"]')

    # 新游分栏
    new_game_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="新游"]')

    # 新游文本
    new_game_text_loc = (MobileBy.ID, 'com.smwl.x7market:id/new_game_sort_rule_desc_tv')

    # 预约分栏
    reserve_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="预约"]')

    # 预约文本
    reserve_text_loc = (MobileBy.ID, 'com.smwl.x7market:id/subscribe_sort_rule_desc_tv')

    # 排行分栏
    rank_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="排行"]')

    # 排行文本
    rank_text_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_game_rank_list_sort_way_tv')

    # 弹幕游戏分栏
    live_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="弹幕游戏"]')

    # 主播头像
    anchor_head_loc = (MobileBy.XPATH, '(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/interactive_game_host_lottie_view"])[1]')

    # 648福利按钮
    welfare_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="648福利"]')

    # 我的领取
    my_receive_loc = (MobileBy.ID, 'com.smwl.x7market:id/today_welfare_mine_receive_tv')

    # 返回按钮（648福利）
    welfare_back_loc = (MobileBy.ID, 'com.smwl.x7market:id/today_welfare_back_iv')

    # 小7月卡按钮
    month_card_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="小7月卡"]')

    # 月卡规则
    month_card_rule_loc = (MobileBy.ID, 'com.smwl.x7market:id/month_card_rule_tv')

    # 返回按钮（月卡）
    month_card_back_loc = (MobileBy.ID, 'com.smwl.x7market:id/month_card_back_iv')

    # 签到按钮
    sign_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_transition_iv')

    # 今日首发/今日推荐
    first_publish_loc = (MobileBy.ID, 'com.smwl.x7market:id/firstPublish_time_word')

    # 返回按钮（今日首发）
    first_publish_back_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_back_iv')

    # 进入直播/群聊
    group_or_live = (MobileBy.ID, 'com.smwl.x7market:id/joinQun')

    # 取消按钮
    cancel_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="取消"]')

    # 群聊输入框
    group_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_editTextMessage_et')

    # 弹幕发送
    barrage_send_loc = (MobileBy.XPATH, '//android.widget.TextView[contains(@text,"加入")]')

    # 直播输入框
    live_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_bottom_tv')

    # 直播精选/预告
    live_title_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_title_tv')

    # 直播精选/预告画面
    live_screen_loc = (MobileBy.XPATH, '//android.view.ViewGroup[@resource-id="com.smwl.x7market:id/live_foreground"]/android.view.ViewGroup')

    # 返回按钮（直播精选/预告）
    live_back_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_game_live_close_iv')

    # 搜索游戏框
    search_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 游戏详情页
    details_title_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="详情"]')

    # 分享按钮
    share_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_more_right_iv')

    # 顶部社区导航栏
    community_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="社区999+"]')

    # 详情页云玩按钮
    cloud_game_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_cloud_game_ll')

    # 开局号
    init_account_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="开局号"]')

    # 我知道了
    know_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="我知道了"]')

    def click_recommend_column(self):
        """
        点击推荐分栏
        :return:
        """
        self.wait_element_is_visible(self.recommend_column_loc, '推荐').click()

    def click_new_game_column(self):
        """
        点击新游分栏
        :return:
        """
        self.wait_element_is_visible(self.new_game_column_loc, '新游').click()

    def click_reserve_column(self):
        """
        点击预约分栏
        :return:
        """
        self.wait_element_is_visible(self.reserve_column_loc, '预约').click()

    def click_rank_column(self):
        """
        点击排行分栏
        :return:
        """
        self.wait_element_is_visible(self.rank_column_loc, '排行').click()

    def enter_live_column(self):
        """
        点击直播分栏
        :return:
        """
        self.wait_element_is_visible(self.live_column_loc, '弹幕游戏').click()

    def enter_live_page(self):
        """
        进入直播
        :return:
        """
        if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="进入直播间"]'):
            self.wait_element_is_visible(self.anchor_head_loc, '主播头像').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/convenient_speech_ll'):
                self.wait_element_is_visible(self.barrage_send_loc, '弹幕发言').click()
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/blessingBagCountDownTopCl'):
                self.return_once()
        else:
            self.get_page_screenshot()
            self.logger.error('没有找到直播间')

    def enter_sign_page(self):
        """
        进入签到页面
        :return:
        """
        self.wait_element_is_visible(self.sign_btn_loc, '签到').click()
        self.delay(3)

    def enter_welfare_page(self):
        """
        进入648福利页面
        :return:
        """
        self.wait_element_is_visible(self.welfare_btn_loc, '648福利').click()
        try:
            if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="648代金券"]') and self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="游戏礼包"]'):
                text = self.wait_element_is_visible(self.my_receive_loc, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('648福利页面异常')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('没有找到对应元素')
            raise e
        finally:
            self.wait_element_is_visible(self.welfare_back_loc, '返回').click()

    def enter_month_card_page(self):
        """
        进入月卡页面
        :return:
        """
        self.wait_element_is_visible(self.month_card_btn_loc, '小7月卡').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_month_game_vouchers_title'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
        try:
            text = self.wait_element_is_visible(self.month_card_rule_loc, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('小7月卡页面异常')
            raise e
        finally:
            self.wait_element_is_visible(self.month_card_back_loc, '返回').click()

    def enter_first_publish_page(self):
        """
        进入今日首发游戏详情页
        :return:
        """
        self.wait_element_is_visible(self.first_publish_loc, '今日首发').click()
        try:
            text = self.wait_element_is_visible(self.details_title_loc, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('没有找到对应元素')
            raise e
        finally:
            self.wait_element_is_visible(self.first_publish_back_loc, '返回').click()

    def enter_group_or_live(self):
        """
        进入直播/群聊
        :return:
        """
        try:
            element = self.wait_element_is_visible(self.group_or_live, '进入直播/群聊').get_text()
            if element == '进入群聊':
                self.wait_element_is_visible(self.group_or_live, '进入群聊').click()
                self.logger.info('进入群聊')
                if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="复制"]'):
                    self.wait_element_is_visible(self.cancel_btn_loc, '群聊礼包').click()
                text = self.wait_element_is_visible(self.group_input_loc, '获取控件文本').get_text()
                return text
            elif element == '进入直播':
                self.wait_element_is_visible(self.group_or_live, '进入直播').click()
                self.logger.info('进入直播')
                text = self.wait_element_is_visible(self.live_btn_loc, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('没有找到对应元素')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)
            raise e

    def enter_live_selection_or_preview(self):
        """
        进入直播精选/直播预告
        :return:
        """
        self.swipe_by_direction('up', action='向上滑动', duration=30000, distance=10000)
        try:
            element = self.wait_element_is_visible(self.live_title_loc, '获取控件文本').get_text()
            if element == '直播精选':
                self.wait_element_is_visible(self.live_screen_loc, '点击直播画面').click()
                self.logger.info('直播精选')
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/blessingBagCountDownTopCl'):
                    self.return_once()
                text = self.wait_element_is_visible(self.live_btn_loc, '获取控件文本').get_text()
                return text
            elif element == '直播预告':
                self.wait_element_is_visible(self.live_screen_loc, '点击直播画面').click()
                self.logger.info('直播预告')
                text = self.wait_element_is_visible(self.live_btn_loc, '获取控件文本').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('没有找到对应元素')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(e)
            raise e

    def enter_search_page(self, game_name):
        """
        进入搜索页
        :param game_name:
        :return:
        """
        self.wait_element_is_visible(self.search_game_loc, '搜索游戏框').click()
        self.wait_element_is_visible(self.search_game_loc, '输入游戏名称').send_keys(game_name)
        self.delay(1)
        self.wait_element_is_visible(self.search_btn_loc, '搜索').click()
        self.delay(2)

    def enter_details_page(self, game_name):
        """
        进入游戏详情页
        :param game_name:
        :return:
        """
        game = (MobileBy.XPATH, f'//android.widget.TextView[@text="{game_name}"]')
        self.wait_element_is_visible(self.search_game_loc, '搜索游戏框').click()
        self.wait_element_is_visible(self.search_game_loc, '输入游戏名称').send_keys(game_name)
        self.delay(1)
        self.wait_element_is_visible(self.search_btn_loc, '搜索').click()
        self.delay(2)
        self.wait_element_is_visible(game, '选择游戏').click()

    def enter_game_share(self):
        """
        进入游戏详情页分享界面
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/myView_title_more_right_iv',5):
            self.wait_element_is_visible(self.share_btn_loc, '分享').click()
        else:
            self.get_page_screenshot()
            self.logger.error('没有找到分享按钮')

    def enter_community_page(self):
        """
        进入社区页
        :return:
        """
        self.wait_element_is_visible(self.community_loc, '进入玩家圈子').click()

    def click_cloud_game(self):
        """
        点击云试玩
        :return:
        """
        self.wait_element_is_visible(self.cloud_game_btn_loc, '点击云玩').click()

    def click_init_account(self):
        """
        点击开局号
        :return:
        """
        self.wait_element_is_visible(self.init_account_loc, '点击开局号').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_title_tv'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
            self.click_remind_text()

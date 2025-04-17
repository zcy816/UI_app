# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/13 10:23
# Author:Test-hejunrong
# File:Game_page.py
# Software:PyCharm

from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from appium.webdriver.common.mobileby import MobileBy
from page_objects.init_account_page import InitAccountPage


class GamePage(AppBasePage, BaseCase):
    name = 'APP首页'

    # 隐私政策同意按钮
    agree_policy_loc = (MobileBy.ID, 'com.smwl.x7market:id/privacy_policy_agree_tv')

    # 弹窗广告关闭按钮
    close_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_dismiss_img')

    # 首页分栏
    home_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("首页")')

    # 新游分栏
    new_game_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("新游")')

    # 预约分栏
    reserve_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("预约")')

    # 排行分栏
    rank_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("排行")')

    # 小7月卡icon
    month_card_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_homepage_month_card_vip_iv')

    # 月卡文本
    month_card_text = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("月卡")')

    # 签到按钮
    sign_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_transition_iv')

    # 今日推荐游戏
    first_recommend_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("今日推荐")')

    # 今日首发游戏
    first_publish_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("今日首发")')

    # 进入直播间
    enter_live_btn = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("进入直播间")')

    # 直播预告时间
    live_time_icon = (MobileBy.ID, 'com.smwl.x7market:id/live_time_entrance_tip_tv')

    # 搜索游戏框
    search_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 游戏详情页
    details_title_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("详情")')

    # 分享按钮
    share_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_more_right_iv')

    # 顶部社区导航栏
    community_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("社区999+")')

    # 详情页云试玩按钮
    cloud_game_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_cloud_try_tv')

    # 开局号
    init_account_loc = (MobileBy.ID, 'com.smwl.x7market:id/init_account_title_tv')

    # 我知道了
    know_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我知道了")')

    # 放心玩
    free_to_play = (MobileBy.ID, 'com.smwl.x7market:id/free_to_play_title_tv')

    # 免费版标签
    free_tag = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_free_tag_click_tv')

    # 游戏折扣标签
    game_discount = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_discount_click_tv')

    def agree_popup_policy(self):
        """
        同意隐私政策弹窗
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/privacy_policy_agree_tv'):
            self.logger.info('弹出隐私政策弹窗')
            self.wait_element_is_visible(self.agree_policy_loc, '同意').click()

    def close_popup_ad(self):
        """
        关闭弹窗广告
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_dismiss_img'):
            self.logger.info('弹出弹窗广告')
            self.wait_element_is_visible(self.close_btn_loc, '关闭').click()

    def enter_home_list(self):
        """
        进入首页分栏
        :return:
        """
        self.wait_element_is_visible(self.home_column_loc, '首页').click()

    def enter_new_game_list(self):
        """
        进入新游列表
        :return:
        """
        self.wait_element_is_visible(self.new_game_column_loc, '新游').click()

    def enter_reserve_list(self):
        """
        进入预约列表
        :return:
        """
        self.wait_element_is_visible(self.reserve_column_loc, '预约').click()

    def enter_rank_list(self):
        """
        进入排行榜列表
        :return:
        """
        self.wait_element_is_visible(self.rank_column_loc, '排行榜').click()

    def enter_sign_page(self):
        """
        进入签到页面
        :return:
        """
        self.wait_element_is_visible(self.sign_btn_loc, '签到').click()
        self.delay(3)

    def enter_guide_page(self):
        """
        进入月卡引导页面
        :return:
        """
        self.wait_element_is_visible(self.month_card_btn_loc, '小7月卡icon').click()
        self.delay(2)
        try:
            text = self.wait_element_is_visible(self.month_card_text, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('小7月卡页面异常')
            raise e

    def enter_first_publish_page(self):
        """
        进入今日推荐/首发游戏详情页
        :return:
        """
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("今日推荐")'):
            self.wait_element_is_visible(self.first_recommend_loc, '今日推荐').click()
        elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("今日首发")'):
            self.wait_element_is_visible(self.first_publish_loc, '今日首发').click()
        else:
            self.get_page_screenshot()
            self.logger.error('没有找到今日推荐/首发')
            return self
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_free_tag_title_tv'):
            self.logger.info('免费版标签')
            self.wait_element_is_visible(self.free_tag, '免费版标签').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_discount_title_tv'):
                self.logger.info('游戏折扣标签')
                self.wait_element_is_visible(self.game_discount, '折扣标签').click()
        elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_discount_title_tv'):
            self.logger.info('游戏折扣标签')
            self.wait_element_is_visible(self.game_discount, '折扣标签').click()
        try:
            text = self.wait_element_is_visible(self.details_title_loc, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('没有找到对应元素')
            raise e

    def enter_live_page(self):
        """
        进入直播间
        :return:
        """
        try:
            self.enter_first_publish_page()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("直播")'):
                self.logger.info('首发游戏正在直播')
                self.wait_element_is_visible(self.enter_live_btn, '进入直播间').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_bottom_tv', 30):
                    self.logger.info('进入直播间成功')
                else:
                    self.get_page_screenshot()
                    self.logger.error('直播间未找到输入框')
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_time_entrance_tip_tv'):
                self.logger.info('主播离开一下')
                self.wait_element_is_visible(self.live_time_icon, '点击直播预告时间').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_bottom_tv', 30):
                    self.logger.info('进入直播间成功')
                else:
                    self.get_page_screenshot()
                    self.logger.error('直播间未找到输入框')
            else:
                self.get_page_screenshot()
                self.logger.error('首发游戏没有进行直播')
        except Exception as e:
            self.get_page_screenshot()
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
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}")', 10):
            search_result = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}")')
            text = self.wait_element_is_visible(search_result, '获取控件文本').get_text()
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('没有搜索出对应游戏')
            return None

    def enter_details_page(self, game_name):
        """
        进入游戏详情页
        :param game_name:
        :return:
        """
        self.wait_element_is_visible(self.search_game_loc, '搜索游戏框').click()
        self.wait_element_is_visible(self.search_game_loc, '输入游戏名称').send_keys(game_name)
        self.delay(1)
        self.wait_element_is_visible(self.search_btn_loc, '搜索').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}").instance(1)', 10):
            game = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}").instance(1)')
            self.delay(1)
            self.wait_element_is_visible(game, '选择游戏').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_free_tag_title_tv'):
                self.logger.info('免费版标签')
                self.wait_element_is_visible(self.free_tag, '免费版标签').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_discount_title_tv'):
                    self.logger.info('游戏折扣标签')
                    self.wait_element_is_visible(self.game_discount, '折扣标签').click()
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_discount_title_tv'):
                self.logger.info('游戏折扣标签')
                self.wait_element_is_visible(self.game_discount, '折扣标签').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("详情")', 5):
                self.logger.info('进入游戏详情页成功')
            else:
                self.get_page_screenshot()
                self.logger.error('没有找到详情页')
        else:
            self.get_page_screenshot()
            self.logger.error('没有搜索出对应游戏')
        self.delay(2)

    def enter_game_share(self):
        """
        进入游戏详情页分享界面
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/myView_title_more_right_iv',10):
            self.wait_element_is_visible(self.share_btn_loc, '分享').click()
        else:
            self.get_page_screenshot()
            self.logger.error('没有找到分享按钮')

    def enter_community_page(self):
        """
        进入社区页
        :return:
        """
        self.wait_element_is_visible(self.community_loc, '进入社区').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/community_publish_sl'):
            self.logger.info('进入社区成功')
        else:
            self.get_page_screenshot()
            self.logger.error('没有找到社区发布按钮')

    def enter_cloud_game(self):
        """
        进入云玩
        :return:
        """
        self.wait_element_is_visible(self.cloud_game_btn_loc, '云试玩').click()

    def enter_init_account(self):
        """
        进入开局号列表
        :return:
        """
        self.wait_element_is_visible(self.init_account_loc, '点击开局号').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_title_tv'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
            self.click_remind_text()
        max_attempts = 5  # 最大尝试次数
        attempts = 0
        iap = InitAccountPage(self.driver)
        while attempts < max_attempts:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/init_account_empty_list_desc'):
                num = int(iap.get_district())
                iap.select_district(f'极速{num - 1}服')
                attempts += 1
            else:
                break

    def enter_free_to_play(self):
        """
        进入放心玩页面
        :return:
        """
        self.wait_element_is_visible(self.free_to_play, '点击放心玩').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我知道了")'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()

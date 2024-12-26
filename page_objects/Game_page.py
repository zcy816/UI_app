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

    # 预约分栏
    reserve_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="预约"]')

    # 排行分栏
    rank_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="排行"]')

    # 直播分栏
    live_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@resource-id="com.smwl.x7market:id/title_text_tv" and @text="直播"]')

    # 弹幕游戏标签
    anchor_head_loc = (MobileBy.XPATH, '(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/interactive_game_tag_iv"])[1]')

    # 小7月卡icon
    month_card_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_homepage_month_card_vip_iv')

    # 月卡文本
    month_card_text = (MobileBy.XPATH, '//android.widget.TextView[@text="月卡"]')

    # 返回按钮（月卡）
    month_card_back_loc = (MobileBy.ID, 'com.smwl.x7market:id/month_card_back_iv')

    # 签到按钮
    sign_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_transition_iv')

    # 今日首发游戏
    first_publish_loc = (MobileBy.ID, 'com.smwl.x7market:id/banner_game_name_tv')

    # 返回按钮（今日首发游戏）
    first_publish_back_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_back_iv')

    # 搜索游戏框
    search_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 搜索游戏
    first_search_game = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/gameName_tv"])[1]')

    # 游戏详情页
    details_title_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="详情"]')

    # 分享按钮
    share_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_more_right_iv')

    # 顶部社区导航栏
    community_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="社区999+"]')

    # 详情页云试玩按钮
    cloud_game_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_cloud_try_tv')

    # 开局号
    init_account_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="开局号"]')

    # 我知道了
    know_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="我知道了"]')

    def enter_recommend_list(self):
        """
        进入推荐列表
        :return:
        """
        self.wait_element_is_visible(self.recommend_column_loc, '推荐').click()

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

    def enter_live_list(self):
        """
        进入直播列表
        :return:
        """
        self.wait_element_is_visible(self.live_column_loc, '直播').click()

    def enter_live_page(self):
        """
        进入直播间
        :return:
        """
        self.wait_element_is_visible(self.live_column_loc, '直播').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/interactive_game_tag_iv'):
            self.wait_element_is_visible(self.anchor_head_loc, '弹幕游戏').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/convenient_speech_ll'):
                self.delay(3)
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
        text = self.wait_element_is_visible(self.first_search_game, '获取控件文本').get_text()
        return text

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
        self.wait_element_is_visible(self.community_loc, '进入社区').click()

    def enter_cloud_game(self):
        """
        点击云试玩
        :return:
        """
        self.wait_element_is_visible(self.cloud_game_btn_loc, '云试玩').click()

    def click_init_account(self):
        """
        点击开局号
        :return:
        """
        self.wait_element_is_visible(self.init_account_loc, '点击开局号').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_title_tv'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
            self.click_remind_text()

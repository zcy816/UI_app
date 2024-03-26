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

    # 预约分栏
    reserve_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="预约"]')

    # 直播分栏
    live_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="直播"]')

    # 直播分栏画面
    live_frame_loc = (MobileBy.XPATH, '(//android.widget.TextView[@resource-id="com.smwl.x7market:id/living_tv"])[1]')

    # 排行榜分栏
    rank_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="排行榜"]')

    # 新游分栏
    newgames_column_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="新游"]')

    # 小7月卡按钮
    monthcard_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="小7月卡"]')

    # 右上角签到按钮
    sign_in_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/under_layer_iv')

    # 密码登录按钮
    login_tv = (MobileBy.XPATH, '//android.widget.TextView[@text="密码登录"]')

    # 今日首发
    first_launch = (MobileBy.ID, 'com.smwl.x7market:id/first_rl')

    # 搜索游戏框
    search_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 游戏详情页
    game_details = (MobileBy.XPATH, '//android.widget.ListView/android.widget.LinearLayout[1]')

    # 顶部社区导航栏
    community_loc = (MobileBy.XPATH, '//android.widget.TextView[contains(@text,"社区")]')

    # 详情页云玩按钮
    cloud_game_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_cloud_game_ll')

    # 我知道了
    know_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="我知道了"]')

    def click_recommend_column(self):
        """
        点击推荐分栏
        :return:
        """
        self.wait_element_is_visible(self.recommend_column_loc, '推荐').click()

    def click_reservation_column(self):
        """
        点击预约分栏
        :return:
        """
        self.wait_element_is_visible(self.reserve_column_loc, '预约').click()

    def click_live_column(self):
        """
        点击直播分栏
        :return:
        """
        self.wait_element_is_visible(self.live_column_loc, '直播').click()
        self.wait_element_is_visible(self.live_frame_loc, '点击直播画面').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/blessingBagCountDownTopCl'):
            self.click_location(530,300)
        else:
            pass

    def click_reserve_column(self):
        """
        点击排行榜分栏
        :return:
        """
        self.wait_element_is_visible(self.rank_column_loc, '排行榜').click()

    def click_newgames_column(self):
        """
        点击新游分栏
        :return:
        """
        self.wait_element_is_visible(self.newgames_column_loc, '新游').click()

    def enter_monthcard_page(self):
        """
        进入月卡页面
        :return:
        """
        self.wait_element_is_visible(self.monthcard_btn_loc, '小7月卡').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_month_game_vouchers_title'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
        else:
            pass

    def enter_signin_page(self):
        """
        进入签到
        :return:
        """
        self.wait_element_is_visible(self.sign_in_btn_loc, '签到').click()

    def enter_firstlaunch_page(self):
        """
        进入今日首发游戏详情页
        :return:
        """
        self.delay(1)
        self.wait_element_is_visible(self.first_launch, '今日首发').click()

    def enter_search_page(self, gamename):
        """
        搜索游戏
        :param gamename:
        :return:
        """
        self.wait_element_is_visible(self.search_game_loc, '进入搜索内页').click()
        self.wait_element_is_visible(self.search_game_loc, '输入游戏名称').send_keys(gamename)
        self.wait_element_is_visible(self.search_btn_loc, '搜索').click()

    def enter_details_page(self):
        """
        进入游戏详情页
        :return:
        """
        self.wait_element_is_visible(self.game_details, '进入游戏详情页').click()

    def enter_community_page(self):
        """
        进入社区
        :return:
        """
        self.wait_element_is_visible(self.game_details, '进入游戏详情页').click()
        # self.wait_element_is_visible(self.community_loc, '进入玩家圈子').click()
        self.click_location(530,165)

    def click_cloudgame(self):
        """
        点击云玩
        :return:
        """
        self.wait_element_is_visible(self.cloud_game_btn_loc, '点击云玩').click()

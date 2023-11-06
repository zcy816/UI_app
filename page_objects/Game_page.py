# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/13 10:23
# Author:xiaobin
# File:Game_page.py
# Software:PyCharm

from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from appium.webdriver.common.mobileby import MobileBy
from page_objects.login_page import LoginPage
from page_objects.navigation_page import NavigationPage

class GamePage(AppBasePage, BaseCase):

    name = 'APP首页'

    # 推荐分栏
    recommend_column_loc = (MobileBy.XPATH,'//*[@text="推荐"]')

    # 预约分栏
    reserve_column_loc = (MobileBy.XPATH,'//*[@text="预约"]')

    # 直播分栏
    live_column_loc = (MobileBy.XPATH,'//*[@text="直播"]')

    # 排行榜分栏
    rank_column_loc = (MobileBy.XPATH,'//*[@text="排行榜"]')

    # 新游分栏
    newgames_column_loc = (MobileBy.XPATH,'//*[@text="新游"]')

    # 小7月卡按钮
    monthcard_btn_loc = (MobileBy.XPATH,'//android.widget.RelativeLayout[1]/android.widget.LinearLayout[2]/android.widget.LinearLayout/android.view.ViewGroup[2]/android.widget.LinearLayout/android.widget.TextView[1]')

    # 右上角签到按钮
    sign_in_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/under_layer_iv')

    # 密码登录按钮
    login_tv = (MobileBy.XPATH,'//*[@text="密码登录"]')

    # 直播画面框
    live_frame_loc = (MobileBy.ID, 'com.smwl.x7market:id/live_display_cover_iv')

    # 今日首发
    first_launch = (MobileBy.ID,'com.smwl.x7market:id/firstPublish_time_word')

    # 搜索游戏框
    search_game = (MobileBy.ID,'com.smwl.x7market:id/search_content')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 游戏详情页
    game_details = (MobileBy.XPATH,'/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.RelativeLayout/android.widget.LinearLayout/android.widget.LinearLayout/android.widget.ListView/android.widget.LinearLayout[1]')

    # 顶部社区导航栏
    community_loc = (MobileBy.XPATH,'//android.widget.HorizontalScrollView/android.widget.LinearLayout/android.widget.TextView[2]')

    # 玩家圈子头像icon
    head_sculpture_icon_loc = (
    MobileBy.ID, '(//android.widget.ImageView[@resource-id="com.smwl.x7market:id/comment_user_avatar_iv"])[1]')

    # 详情页云玩按钮
    cloud_game_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_cloud_game_ll')

    def click_recommend_column(self):
        """
        点击推荐分栏
        :return:
        """
        self.wait_element_is_visible(self.recommend_column_loc,'推荐').click()


    def click_reservation_column(self):
        """
        点击预约分栏
        :return:
        """
        self.wait_element_is_visible(self.reserve_column_loc,'预约').click()


    def click_live_column(self):
        """
        点击直播分栏
        :return:
        """
        self.wait_element_is_visible(self.live_column_loc,'直播').click()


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
        self.wait_element_is_visible(self.newgames_column_loc,'新游').click()


    def enter_monthcard_page(self):
        """
        进入月卡页面
        :return:
        """
        self.wait_element_is_visible(self.monthcard_btn_loc,'小7月卡').click()


    def enter_signin_page(self):
        """
        进入签到
        :return:
        """
        self.wait_element_is_visible(self.sign_in_btn_loc, '签到').click()
        if self.wait(MobileBy.XPATH,'//*[@text="忘记密码"]'):
            LoginPage.login(self,'we123', '123456')
        elif self.wait(MobileBy.XPATH,'//*[@text="验证码登录"]'):
            self.wait_element_is_visible(self.login_tv,'密码登录')
            LoginPage.login(self, 'we123', '123456')
        else:
            pass


    def enter_live_page(self):
        """
        进入直播内页
        :return:
        """
        self.wait_element_is_visible(self.live_column_loc, '直播').click()
        self.wait_element_is_visible(self.live_frame_loc,'点击直播画面').click()


    def enter_firstlaunch_page(self):
        """
        进入今日首发游戏详情页
        :return:
        """
        self.wait_element_is_visible(self.first_launch, '今日首发').click()


    def enter_details_page(self,gamename):
        """
        进入游戏详情页
        :return:
        """
        self.wait_element_is_visible(self.search_game, '进入搜索内页').click()
        self.wait_element_is_visible(self.search_game, '输入游戏名称').send_keys(gamename)
        self.wait_element_is_visible(self.search_btn_loc, '搜索').click()
        self.wait_element_is_visible(self.game_details, '进入游戏详情页').click()


    def enter_community_page(self):
        """
        进入社区
        :return:
        """
        self.wait_element_is_visible(self.community_loc, '进入玩家圈子').click()


    def enter_post_page(self):
        """
        进入帖子内页
        :return:
        """
        self.wait_element_is_visible(self.community_loc, '进入玩家圈子').click()
        self.wait_element_is_visible(self.head_sculpture_icon_loc,'进入帖子内页').click()


    def click_cloud_game(self):
        """
        点击云玩
        :return:
        """
        self.wait_element_is_visible(self.cloud_game_btn_loc, '点击云玩').click()


if __name__ == '__main__':
    from appium import webdriver

    desird_caps = {
        "platformName": "Android",
        "platformVersion": "10",
        # "deviceName": "emulator-5560",
        "deviceName": "79URX19327008558",
        "appPackage": "com.smwl.x7market",
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        # 不清理缓存数据
        'noReset': True
        # 测试前后会卸载相关APP，必现搭配APP参数使用，否则会报错
        # 'fullReset': True,
        # 'app': 'D:../xx.apk'
    }
    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    gp = GamePage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('游戏')
    gp.enter_details_page('demoandroid')
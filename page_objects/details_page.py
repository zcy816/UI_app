# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: details_page.py
# @Author:hejunrong
# @Time : 2023/10/17 9:52

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver

class DetailsPage(AppBasePage, BaseCase):
    name = '游戏详情页'

    # 搜索游戏框
    search_game = (MobileBy.ID, 'com.smwl.x7market:id/search_content')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/searchFrag_search')

    # 进入游戏详情页
    game_details = (MobileBy.XPATH,'/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.RelativeLayout/android.widget.LinearLayout/android.widget.LinearLayout/android.widget.ListView/android.widget.LinearLayout[1]')

    # 顶部游戏详情页导航栏
    details_loc = (MobileBy.XPATH,'//android.widget.HorizontalScrollView/android.widget.LinearLayout/android.widget.TextView[1]')

    # 详情页下载按钮
    details_download_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/game_detail_download_tv')

    # 详情页云玩按钮
    cloud_game_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/game_detail_cloud_game_ll')

    # 顶部社区导航栏
    community_loc = (MobileBy.XPATH,'//android.widget.HorizontalScrollView/android.widget.LinearLayout/android.widget.TextView[2]')

    # 点赞图标
    praise_icon_loc = (MobileBy.XPATH,'//android.widget.RelativeLayout[1]/android.widget.RelativeLayout/android.widget.LinearLayout/android.widget.LinearLayout[2]/android.widget.LinearLayout[1]/android.widget.LinearLayout/android.widget.LinearLayout/android.widget.ImageView')
    # 评论图标
    comment_icon_loc = (MobileBy.XPATH,'//android.widget.RelativeLayout[1]/android.widget.RelativeLayout/android.widget.LinearLayout/android.widget.LinearLayout[2]/android.widget.LinearLayout[2]/android.widget.ImageView')
    # 社区页评论输入框
    comment_input_loc = (MobileBy.ID,'com.smwl.x7market:id/myview_userReply_gameImpress_tv')
    # 评论发送图标
    send_icon_loc = (MobileBy.ID,'com.smwl.x7market:id/yunXin_messageEdit_commit_iv')

    # 确定按钮
    confirm_btn_loc = (MobileBy.XPATH,'//*[@text="确定"]')

    # 真实姓名
    realname_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[1]')
    # 身份证号码
    idcard_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[2]')
    # 确认提交按钮
    submission_btn_loc = (MobileBy.XPATH, '//*[@text="确认提交"]')
    # 认证成功title
    authentication_success = (MobileBy.XPATH, '//*[@text="恭喜你，验证成功"]')


    # def home_search(self,gamename):
    #     """
    #     首页搜索
    #     :param gamename:
    #     :return:
    #     """
    #     if self.wait(MobileBy.ID,'com.smwl.x7market:id/search_content'):
    #         self.wait_element_is_visible(self.search_game,'搜索游戏').send_keys(gamename)
    #         self.wait_element_is_visible(self.search_btn_loc,'点击搜索').click()
    #         text1 = self.wait_element_is_visible(MobileBy.XPATH,'//*[@text={}]'.format(gamename)).get_text()
    #         self.logger.info('搜索游戏功能正常')
    #         return text1
    #     else:
    #         self.get_page_screenshot()
    #         self.logger.error('搜索游戏功能异常')
    #
    #
    # def enter_details(self,gamename):
    #     """
    #     进入游戏详情页
    #     :param gamename:
    #     :return:
    #     """
    #     self.wait_element_is_visible(self.game_details,'进入游戏详情页').click()
    #     if self.wait(MobileBy.XPATH,'//*[@text={}]'.format(gamename)) and self.wait(MobileBy.XPATH,'//android.widget.HorizontalScrollView/android.widget.LinearLayout/android.widget.TextView[1]'):
    #         text2 = self.wait_element_is_visible(self.details_loc,'获取控件文本').get_text()
    #         self.logger.info('进入游戏详情页正常')
    #         return text2
    #     else:
    #         self.get_page_screenshot()
    #         self.logger.error('进入游戏详情页异常')

    def details_download(self):
        """
        详情页下载功能
        :param btn_loc:
        :return:
        """
        self.wait_element_is_visible(self.details_download_btn_loc, '点击下载').click()
        try:
            text = self.get_toast_msg()
            return text
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('流量提醒弹窗正常')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                # return self.get_toast_msg()
            else:
                self.logger.error('小7温馨提示未出现')
                raise e


    def cloud_game(self):
        """
        详情页云玩功能
        :return:
        """
        self.wait_element_is_visible(self.cloud_game_btn_loc, '点击云玩').click()


    def community(self):
        """
        社区页评论
        :return:
        """
        self.wait_element_is_visible(self.community_loc,'进入玩家圈子').click()
        try:
            if self.wait(MobileBy.XPATH,'//*[@text="只看楼主"]'):
                self.wait_element_is_visible(self.comment_icon_loc,'点击评论').click()
                self.wait_element_is_visible(self.comment_input_loc,'输入评论内容').send_keys('test')
                self.wait_element_is_visible(self.send_icon_loc, '发送').click()
                self.logger.info('帖子内页正常')
            else:
                self.get_page_screenshot()
                self.logger.error('帖子内页异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def authentication(self):
        """
        实名认证
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//*[@text="根据国家相关法律，需要进行实名认证"]'):
                self.wait_element_is_visible(self.realname_input_loc, '姓名').send_keys('陈铭')
                self.wait_element_is_visible(self.idcard_input_loc, '身份证号码').send_keys('500104199807270010')
                self.wait_element_is_visible(self.submission_btn_loc, '确认提交').click()
                text = self.wait_element_is_visible(self.authentication_success, '获取文本信息').get_text()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('实名认证页面异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e

if __name__ == '__main__':
    from appium import webdriver
    from appium.webdriver.common.mobileby import MobileBy
    from common.base_case import BaseCase
    from page_objects.Game_page import GamePage


    desird_caps = {
        "platformName": "Android",
        "deviceName": "79URX19327008558",
        "appPackage": "com.smwl.x7market",
        # "automationName": 'UIAutomator2',
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        "unicodeKeyboard": True,
        # 不清理缓存数据
        'noReset': True
        # 测试前后会卸载相关APP，必现搭配APP参数使用，否则会报错
        # 'fullReset': True,
        # 'app': 'D:../xx.apk'
    }

    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    page = GamePage(driver)
    pg = NavigationPage(driver)
    pg.switch_navigation('游戏')
    page.enter_details_page()
    dp = DetailsPage(driver)
    dp.details_download()
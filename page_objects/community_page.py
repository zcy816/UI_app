# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: community_page.py
# @Author:hejunrong
# @Time : 2023/11/2 14:47

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class CommunityPage(AppBasePage, BaseCase):
    name = '玩家圈子'

    # 帖子搜索
    search_input_loc = (MobileBy.ID,'com.smwl.x7market:id/community_search_rl')

    # 搜索输入框
    search_input_loc2 = (MobileBy.ID,'com.smwl.x7market:id/community_search_et')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/community_search_tv')

    # 搜索第一条帖子
    search_first_post = (MobileBy.XPATH,'//androidx.recyclerview.widget.RecyclerView[@resource-id="com.smwl.x7market:id/search_result_rv"]/android.widget.LinearLayout[1]')

    # 搜索最新
    search_new_loc = (MobileBy.ID,'com.smwl.x7market:id/search_result_newest_tv')

    # 搜索返回
    search_back_loc = (MobileBy.ID,'com.smwl.x7market:id/community_search_back_iv')

    # 新建帖子按钮
    create_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/community_publish_sl')

    # 评论输入框
    comment_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/myview_userReply_gameImpress_tv')

    # 内容编辑
    edit_content_loc = (MobileBy.ID, 'com.smwl.x7market:id/ed_user_comment')

    # 发布按钮
    release_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/video_publish_tv')

    # 发布顺序
    order_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/view_comment_select_order_iv')

    # 最新发布
    new_release_loc = (MobileBy.ID, 'com.smwl.x7market:id/community_newest_comment_order')

    # 更多按钮
    more_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_more_operate_tv')

    # 云信输入框
    comment_input_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_editTextMessage_et')

    # 云信发送按钮
    send_icon_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_commit_iv')

    # 草稿箱
    draft_icon_loc = (MobileBy.ID, 'com.smwl.x7market:id/imageview_title_right')

    # 编辑
    edit_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="编辑"]')

    # 删除
    delete_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_edit_send_comment_delete_iv')

    # 确定
    confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')

    # 返回
    back_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_back_iv')

    def release_post(self, content):
        """
        发布帖子
        :param content:
        :return:
        toast:发布成功(无法捕获)
        """
        self.wait_element_is_visible(self.create_btn_loc, '新建').click()
        self.wait_element_is_visible(self.edit_content_loc, '输入文本').send_keys(content)
        self.wait_element_is_visible(self.draft_icon_loc, '草稿箱').click()
        self.wait_element_is_visible(self.back_btn_loc, '返回').click()
        self.wait_element_is_visible(self.release_btn_loc, '发布').click()

    def search_post(self, content):
        """
        搜索进入帖子内页
        :param content:
        :return:
        """
        self.wait_element_is_visible(self.search_input_loc,'搜索输入框').click()
        self.wait_element_is_visible(self.search_input_loc2,'输入文本').send_keys(content)
        self.wait_element_is_visible(self.search_btn_loc,'搜索').click()
        self.wait_element_is_visible(self.search_new_loc,'最新').click()
        self.wait_element_is_visible(self.search_first_post,'进入内页').click()

    def slide_post(self, content):
        """
        滑动进入帖子内页
        :param content:
        :return:
        """
        action = '点击已发布的帖子'
        loc = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(content))
        while True:
            # 1、先获取当前页面的xml
            page_source = self.driver.page_source
            try:
                self.wait_element_is_visible(loc, action).get_text()
            except Exception as e:
                # 3、没有找到就向上滑
                self.swipe_by_direction('up', action=action, duration=300, distance=500)
                self.delay(0.5)
                # 再比较当前页面xml有没有变化
                temp = self.driver.page_source
                if page_source == temp:
                    # 滑到群聊页面底部，退出循环
                    break
            else:
                # 如果找到了，退出循环
                break
        text = self.wait_element_is_visible(self.like_num_loc,'获取控件文本').get_text()
        self.wait_element_is_visible(loc, action).click()
        return text

    def check_release(self,content):
        """
        判断是否发帖成功
        :param content:
        :return:
        """
        if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(content)):
            return True
        else:
            return False

    def delete_post(self):
        """
        删除帖子
        :return:
        toast:删除成功（无法捕获）
        """
        try:
            self.wait_element_is_visible(self.more_btn_loc, '更多').click()
            self.wait_element_is_visible(self.edit_btn_loc, '编辑').click()
            self.wait_element_is_visible(self.delete_btn_loc, '删除').click()
            self.delay(0.5)
            self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def comment_post(self,content):
        """
        评论帖子
        :param content:
        :return:
        toast:发布成功
        """
        self.wait_element_is_visible(self.comment_input_loc, '点击评论输入框').click()
        self.wait_element_is_visible(self.comment_input_loc2, '输入内容').send_keys(content)
        self.delay(0.5)
        self.wait_element_is_visible(self.send_icon_loc, '发送').click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            raise e


if __name__ == '__main__':
    from appium import webdriver
    from appium.webdriver.common.mobileby import MobileBy
    from common.base_case import BaseCase
    from page_objects.Game_page import GamePage
    from page_objects.navigation_page import NavigationPage


    desird_caps = {
        "platformName": "Android",
        "deviceName": "5596f2",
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
    page.enter_search_page('demoandroid')
    page.enter_community_page()
    cp = CommunityPage(driver)
    cp.delete_post()
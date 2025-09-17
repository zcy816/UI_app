# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/18 15:15
# Author:Test-hejunrong
# File:IM_page.py
# Software:PyCharm

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from appium.webdriver.common.touch_action import TouchAction


class IMPage(AppBasePage, BaseCase):
    name = '群聊页面'

    # 不常用群聊
    not_common_im_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("不常用群聊")')

    # 群聊输入框
    im_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_editTextMessage_et')

    # 发送按钮
    send_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_commit_tv')

    # 撤回按钮
    withdraw_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("撤回")')

    # 删除按钮
    delete_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("删除")')

    # 表情按钮
    emoji_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_emoji_iv')

    # 自定义表情
    customize_emoji = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.ImageButton").instance(1)')

    # 添加按钮
    add_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/sticker_thumb_image").instance(0)')

    # 添加表情
    add_emoji_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().className("android.widget.RelativeLayout").instance(2)')

    # 一键获取
    request_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/request_tv')

    # 选择图片
    select_picture = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/picker_photo_grid_item_select").instance(0)')

    # 确定按钮
    confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_album_community_send_tv')

    # 整理按钮
    sort_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/toolbar_right_operate_tv')

    # 选择表情
    select_emoji = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/item_x7FaceManage_checkBox").instance(0)')

    # 删除表情
    delete_emoji_loc = (MobileBy.ID, 'com.smwl.x7market:id/act_x7FaceManage_delete_tv')

    # 返回按钮
    back_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/toolbar_back_iv')

    # 工具栏
    tool_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_addPic_iv')

    # 图片
    picture_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("发图片")')

    # 发送图片
    send_picture_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_album_send_image_number_tv')

    # 列表右上角按钮
    operate_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/act_myGroup_more_operate_iv')

    # 创建群聊
    create_im_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_popup_item_create_group_tv')

    # 搜索群聊
    search_im_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_popup_item_search_group_tv')

    # 群聊更多
    more_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/toolbar_right_iv')

    # 领取
    receive_gift_loc = (MobileBy.ID, 'com.smwl.x7market:id/credit_gift_look')

    def enter_im_page(self, name):
        """
        根据群聊名称进入指定群聊页面
        :param name:
        :return:
        """
        action = f'进入群聊：{name}'
        loc = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{name}").instance(0)')
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{name}").instance(0)'):
            try:
                self.wait_element_is_visible(loc, action).click()
            except Exception as e:
                self.logger.error('未找到群聊：{}'.format(name))
                raise Exception('未找到群聊：{}'.format(name)) from e
        elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("不常用群聊")'):
            self.wait_element_is_visible(self.not_common_im_loc, '不常用群聊').click()
            try:
                self.wait_element_is_visible(loc, action).click()
            except Exception as e:
                self.logger.error('未找到群聊：{}'.format(name))
                raise Exception('未找到群聊：{}'.format(name)) from e
        else:
            self.get_page_screenshot()
            self.logger.error('未找到群')

    def create_im(self):
        """
        创建群聊
        :return:
        """
        self.wait_element_is_visible(self.operate_btn_loc, '右上角操作').click()
        self.wait_element_is_visible(self.create_im_loc, '创建群聊').click()

    def search_im(self):
        """
        搜索群聊
        :return:
        """
        self.wait_element_is_visible(self.operate_btn_loc, '右上角操作').click()
        self.wait_element_is_visible(self.search_im_loc, '搜索群聊').click()

    def send_messages(self, msg):
        """
        发送消息/通用表情
        :param msg: 消息内容
        :return:
        """
        try:
            self.wait_element_is_visible(self.im_input_loc, '群聊输入框').send_keys(msg)
            self.wait_element_is_visible(self.send_btn_loc, '发送消息').click()
            self.delay(3)
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('定位群聊输入框异常')
            raise e

    def send_picture(self):
        """
        发送图片
        :return:
        """
        try:
            self.wait_element_is_visible(self.tool_btn_loc, '工具栏').click()
            self.wait_element_is_visible(self.picture_btn_loc, '图片').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("小7手游需获取如下权限")'):
                self.wait_element_is_visible(self.request_btn_loc, '一键获取').click()
            self.system_allow_permission()
            self.wait_element_is_visible(self.select_picture, '选择图片').click()
            self.wait_element_is_visible(self.send_picture_loc, '发送图片').click()
            self.delay(5)
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('定位群聊图片栏异常')
            raise e

    def handle_message(self, msg=None, action='withdraw', msg_type='text'):
        """
        处理消息（撤回或删除）
        :param msg: 被处理的消息内容
        :param action: 操作类型 ('withdraw' 或 'delete')
        :param msg_type: 消息类型 ('text' 或 'picture')
        :return:
        """
        max_attempts = 10  # 最大尝试次数
        attempts = 0

        while attempts < max_attempts:
            try:
                if msg_type == 'text' and msg:
                    locator = f'new UiSelector().text("{msg}").instance(0)'
                elif msg_type == 'picture':
                    locator = 'new UiSelector().resourceId("com.smwl.x7market:id/message_item_thumb_thumbnail").instance(0)'
                elif msg_type == 'share':
                    locator = 'new UiSelector().resourceId("com.smwl.x7market:id/x7_im_nim_message_item_deal_share_rootView").instance(0)'
                else:
                    self.logger.error('无效的消息类型或消息内容')
                    return

                if self.wait(MobileBy.ANDROID_UIAUTOMATOR, locator):
                    ele = self.driver.find_element(MobileBy.ANDROID_UIAUTOMATOR, locator)
                    TouchAction(self.driver).long_press(ele).perform()
                    if self.wait(MobileBy.ID, 'com.smwl.x7market:id/message_long_press_rv'):
                        if action == 'withdraw':
                            self.wait_element_is_visible(self.withdraw_btn_loc, '撤回按钮').click()
                            self.logger.info(f'{msg_type} 撤回成功')
                        elif action == 'delete':
                            self.wait_element_is_visible(self.delete_btn_loc, '删除按钮').click()
                            self.logger.info(f'{msg_type} 删除成功')
                        self.delay(1)
                    else:
                        attempts += 1
                        self.delay(1)
                else:
                    self.logger.info(f'不存在需要处理的 {msg_type}')
                    break
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error(f'处理 {msg_type} 异常: {e}')
                raise e

    def check_element(self, element_type='message', content=None):
        """
        检查元素是否存在
        :param element_type: 元素类型 ('message', 'alert', 'picture')
        :param content: 消息内容 (仅在 element_type 为 'message' 时使用)
        :return: bool
        """
        try:
            if element_type == 'message' and content:
                locator = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{content}")')
            elif element_type == 'alert':
                locator = (MobileBy.ID, 'com.smwl.x7market:id/message_item_alert')
            elif element_type == 'picture':
                locator = (MobileBy.ID, 'com.smwl.x7market:id/message_item_thumb_thumbnail')
            else:
                self.logger.error('无效的元素类型或内容')
                return False

            if self.wait(*locator):
                return True
            else:
                return False
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(f'检查 {element_type} 失败: {e}')
            raise e

    def add_emoji(self):
        """
        添加自定义表情
        :return:
        toast:成功添加1张图片到我的收藏
        """
        try:
            self.wait_element_is_visible(self.emoji_btn_loc, '表情').click()
            self.wait_element_is_visible(self.customize_emoji, '自定义表情').click()
            self.wait_element_is_visible(self.add_btn_loc, '添加').click()
            self.wait_element_is_visible(self.add_emoji_loc, '添加表情').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("小7手游需获取如下权限")'):
                self.wait_element_is_visible(self.request_btn_loc, '一键获取').click()
            self.system_allow_permission()
            self.wait_element_is_visible(self.select_picture, '选择图片').click()
            self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()
            self.delay(0.5)
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('添加表情失败')
            raise e

    def delete_emoji(self):
        """
        删除自定义表情
        :return:
        toast:成功删除1个表情
        """
        self.wait_element_is_visible(self.sort_btn_loc, '整理').click()
        self.wait_element_is_visible(self.select_emoji, '选择表情').click()
        self.wait_element_is_visible(self.delete_emoji_loc, '删除表情').click()
        try:
            toast = self.get_toast_msg()
            self.wait_element_is_visible(self.back_btn_loc, '返回群聊聊天页').click()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('删除表情失败')
            raise e

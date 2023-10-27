# !/usr/bin/env python3.12
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: service_page.py
# @Author:hejunrong
# @Time : 2023/10/08

import time
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from page_objects.navigation_page import NavigationPage
from appium import webdriver
class ServicePage(AppBasePage, BaseCase):
    name = '客服页面'

    # 联系人工客服按钮
    ManualService_btn_loc = (MobileBy.XPATH,'//*[@text="联系人工客服"]')
    # 取消排队按钮
    Dequeue_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/ysf_btn_msg_event_base')
    # 退出咨询文本
    Exit_title_loc = (MobileBy.ID,'com.smwl.x7market:id/ysf_message_item_separator_text')

    # 结束会话按钮
    EndSession_btn_loc = (MobileBy.XPATH, '//*[@text="结束会话"]')
    EndSession_bottom_btn_loc = (MobileBy.XPATH, 'com.smwl.x7market:id/ysf_action_menu_icon')
    EndSession_top_btn_loc = (MobileBy.ID, '//android.widget.RelativeLayout/android.widget.LinearLayout[2]/android.widget.LinearLayout/android.widget.LinearLayout/android.widget.LinearLayout[1]/android.widget.ImageView')

    # 确定按钮
    Confirm_btn_loc = (MobileBy.XPATH,'//*[@text="确定"]')

    # 评价按钮
    Evaluate_bottom_btn_loc = (MobileBy.XPATH, '//*[@text="评价"]')
    Evaluate_top_btn_loc = (MobileBy.XPATH, '//android.widget.RelativeLayout/android.widget.LinearLayout[2]/android.widget.LinearLayout/android.widget.LinearLayout/android.widget.LinearLayout[2]/android.widget.ImageView')

    # 评价输入
    Evaluate_input_loc = (MobileBy.ID, 'com.smwl.x7market:id/ysf_evaluation_dialog_et_remark')
    # 提交评价
    Submit_input_loc = (MobileBy.ID,'com.smwl.x7market:id/ysf_btn_submit')

    # 处理进度查询按钮
    ProcessingProgress_btn_loc = (MobileBy.XPATH,'//*[@text="处理进度查询"]')
    # 反馈记录title
    Record_title_loc =  (MobileBy.XPATH,'//*[@text="反馈记录"]')
    # 催单按钮
    Reminder_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/qiyu_work_order_item_reminders_tv')
    # 补充按钮
    Supplement_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/qiyu_work_order_item_goto_reply_tv')
    # 发送按钮
    Send_btn_loc = (MobileBy.XPATH,'//*[@text="发送"]')

    # 购买充值问题按钮
    PurchasereCharge_btn_loc = (MobileBy.XPATH,'//*[@text="购买充值问题"]')
    # 机器人交互问答
    Interactive_btn_loc = (MobileBy.XPATH,'//*[@text="请选择您要咨询的问题："]')

    # 用户输入框
    Feedback_input_loc = (MobileBy.ID,'com.smwl.x7market:id/editTextMessage')
    # 发送按钮
    SendMessage_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/send_message_button')


    # 有用按钮
    Useful_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/ysf_robot_evaluate_useful_text')
    # 没用按钮
    Useless_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/ysf_robot_evaluate_useless_text')
    # 热门问题title
    HotProblem_title_loc = (MobileBy.ID,'com.smwl.x7market:id/ysf_clickable_list_header_text')
    # 换一换按钮
    ListChange_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/ysf_clickable_list_change_text')


    # 客服页面机器人对话
    def robot(self):
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/ysf_message_item_notification_label'):
            text = self.wait_element_is_visible(self.HotProblem_title_loc,'获取按钮文本').get_text()
            self.logger.info('客服机器人正常')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('客服机器人异常')

    # 自提工单
    # def input(self):
    #     self.wait_element_is_visible(self.Feedback_input_loc,'输入内容').send_keys('111111')
    #     self.wait_element_is_visible(self.SendMessage_btn_loc,'点击发送').click()
    #     if self.wait(MobileBy.ID,'com.smwl.x7market:id/ysf_robot_evaluate_useless'):
    #         text1 = self.wait_element_is_visible(self.Useful_btn_loc,'获取按钮文本').get_text()
    #         text2 = self.wait_element_is_visible(self.Useless_btn_loc,'获取按钮文本').get_text()
    #         self.logger.info('自提工单正常')
    #         return text1,text2
    #     else:
    #         self.get_page_screenshot()
    #         self.logger.error('自提工单异常')

    # 联系人工客服
    def contact(self):
        self.wait_element_is_visible(self.ManualService_btn_loc,'点击联系人工客服').click()
        # 从排队中状态到排到队状态
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/ysf_btn_msg_event_base'):
            text1 = self.wait_element_is_visible(self.Dequeue_btn_loc, '获取按钮文本').get_text()
            # self.wait_element_is_visible(self.Dequeue_btn_loc, '点击取消排队').click()
            self.logger.info('排队中状态')
            if self.wait(MobileBy.XPATH, 'com.smwl.x7market:id/ysf_action_menu_icon'):
                self.wait_element_is_visible(self.Feedback_input_loc, '输入内容').send_keys('测试')
                self.wait_element_is_visible(self.SendMessage_btn_loc, '发送消息').click()
                self.logger.info('排队成功')
            else:
                self.wait_element_is_visible(self.Dequeue_btn_loc, '点击取消排队').click()
                self.logger.info('取消排队成功')
            return text1

        # 无需排队状态
        elif self.wait(MobileBy.XPATH, 'com.smwl.x7market:id/ysf_action_menu_icon'):
            # text2 = self.wait_element_is_visible(self.EndSession_btn_loc, '获取按钮文本').get_text()
            self.wait_element_is_visible(self.Feedback_input_loc,'输入内容').send_keys('测试用一个评价')
            self.wait_element_is_visible(self.SendMessage_btn_loc,'发送消息').click()
            self.logger.info('无需排队')
            if self.wait(MobileBy.XPATH, '//*[@text="评价"]'):
                self.wait_element_is_visible(self.Evaluate_bottom_btn_loc, '点击评价按钮').click()
                self.logger.info('等待评价弹窗成功')
                if self.wait(MobileBy.XPATH, '//*[@text="请对本次服务进行评价"]'):
                    self.logger.info('评价弹窗正常')
                    self.wait_element_is_visible(self.Evaluate_input_loc, '输入评价内容').send_keys('测试')
                    self.wait_element_is_visible(self.Submit_input_loc, '提交评价').click()
                    if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                        self.logger.info('提交评价成功')
                        return self.get_toast_msg()
                    else:
                        self.get_page_screenshot()
                        self.logger.error('提交评价失败')

                elif self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]'):
                    self.logger.info('评价已超时')
                    return self.get_toast_msg()

                else:
                    self.get_page_screenshot()
                    self.logger.error('评价弹窗异常')

            else:
                self.get_page_screenshot()
                self.logger.error('等待评价弹窗失败')
            # return text2
        else:
            self.get_page_screenshot()
            self.logger.error('排队异常状态')

    # 底部结束会话按钮
    def endsession_bottom(self):
        self.wait_element_is_visible(self.EndSession_btn_loc,'点击结束会话').click()
        #toast:“已收到您的催单，正在加急处理中，请耐心等待”

    # 顶部结束会话图标
    def endsession_top(self):
        self.wait_element_is_visible(self.EndSession_top_btn_loc,'点击结束会话').click()
        if self.wait(MobileBy.XPATH,'//*[@text="确认退出对话？"]'):
            self.wait_element_is_visible(self.Confirm_btn_loc,'确定')
            self.logger.info('您已退出咨询')
            #toast:"您已退出咨询"
        else:
            self.get_page_screenshot()
            self.logger.error('没有捕获到页面上的元素')

    # 底部评价按钮
    def evaluate_bottom(self):
        if self.wait(MobileBy.XPATH, '//*[@text="评价"]'):
            self.wait_element_is_visible(self.Evaluate_bottom_btn_loc,'点击评价按钮').click()
            if self.wait(MobileBy.XPATH,'//*[@text="请对本次服务进行评价"]'):
                self.wait_element_is_visible(self.Evaluate_input_loc,'输入评价内容').send_keys('测试')
                self.wait_element_is_visible(self.Submit_input_loc,'提交评价').click()
                self.logger.info('评价成功')
            elif self.get_toast_msg():
                self.logger.info('重复评价')
                # toast:"您已评价过了哦~"
            else:
                self.get_page_screenshot()
                self.logger.error('评价失效')
        else:
            self.get_page_screenshot()
            self.logger.error('评价弹窗未弹出')

    # 顶部评价图标
    def evaluate_top(self):
        self.wait_element_is_visible(self.Evaluate_top_btn_loc, '点击评价按钮').click()
        if self.wait(MobileBy.XPATH, '//*[@text="请对本次服务进行评价"]'):
            self.wait_element_is_visible(self.Evaluate_input_loc, '输入评价内容').send_keys('测试')
            self.wait_element_is_visible(self.Submit_input_loc, '提交评价').click()
            self.logger.info('评价弹窗正常')
        elif self.get_toast_msg():
            self.logger.info('评价超时')
            # toast:"当前状态不能评价"
        else:
            self.get_page_screenshot()
            self.logger.error('评价失效')


    # 处理进度查询页面
    def schedule(self):
        self.wait_element_is_visible(self.ProcessingProgress_btn_loc,'点击处理进度查询').click()
        if self.wait(MobileBy.XPATH,'//*[@text="反馈记录"]'):
            text = self.wait_element_is_visible(self.Record_title_loc,'反馈记录title').get_text()
            self.logger.info('反馈页面跳转正常')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('反馈页面跳转异常')
    # 催单
    def reminder(self):
        self.wait_element_is_visible(self.Reminder_btn_loc,'催单').click()
        # toast:“已收到您的催单，正在加急处理中，请耐心等待”

    # 补充
    def Supplement(self):
        self.wait_element_is_visible(self.Supplement_btn_loc,'补充').click()
        if self.wait(MobileBy.ID,'com.smwl.x7market:id/send_message_button'):
            self.logger.info('输入反馈正常')
        else:
            self.logger.error('未弹出输入反馈')

    def purchasere(self): # 购买充值问题
        self.wait_element_is_visible(self.PurchasereCharge_btn_loc,'点击购买充值问题').click()
        if self.wait(MobileBy.XPATH,'//*[@text="请选择您要咨询的问题："]'):
            text = self.wait_element_is_visible(self.Interactive_btn_loc).get_text()
            self.logger.info('机器人交互正常')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('机器人交互异常')


if __name__ == '__main__':
    desird_caps = {
        "platformName": "Android",
        "deviceName": "79URX19327008558",
        "appPackage": "com.smwl.x7market",
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        # 不清理缓存数据
        'noReset': True
        }

    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    page = NavigationPage(driver)
    page.switch_navigation('我的')
    SP = ServicePage(driver)
    SP.robot()
# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/13 10:23
# Author:xiaobin
# File:game_page.py
# Software:PyCharm

from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from appium.webdriver.common.mobileby import MobileBy
from page_objects.login_page import LoginPage

class Gamepage(AppBasePage, BaseCase):

    name = 'APP首页'

    # 右上角签到按钮
    sign_in_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/under_layer_iv')

    # 签到按钮
    sign_in_btn = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_tv')

    # 登录弹窗
    login_tv = (MobileBy.PARTIAL_LINK_TEXT, '登录')

    # 选择签到抽奖卡片
    draw_card = (MobileBy.ID, 'com.smwl.x7market:id/signature_reverse_cards_front_rl')

    # 抽奖结果
    result_card = (MobileBy.LINK_TEXT, '恭喜你获得')

    def sign_in(self):
        self.wait_element_is_visible(self.sign_in_btn_loc, '右上角签到按钮').click()
        try:
            self.wait_element_is_visible(self.sign_in_btn, '签到按钮').click()
            if '登录' in self.wait(self.login_tv, '登录弹窗文本'):
                LoginPage.login('we123', '123456')
                self.wait_element_is_visible(self.sign_in_btn, '签到按钮').click()
                self.wait_element_is_visible(self.draw_card, '卡片抽奖').click()

                if self.get_toast_msg() == '暂不支持使用模拟器进行签到哦~':
                    return '模拟器不支持签到'
                elif self.get_toast_msg() == '抱歉，您的小7账号已经签到过啦，请明天再来~':
                    return '今天已签到'
                elif self.wait(self.result_card, '签到奖励'):
                    return '签到成功'
                else:
                    self.get_page_screenshot()
                    self.logger.error('签到异常')
            else:
                if self.get_toast_msg() == '暂不支持使用模拟器进行签到哦~':
                    return '模拟器不支持签到'
                elif self.get_toast_msg() == '抱歉，您的小7账号已经签到过啦，请明天再来~':
                    return '今天已签到'
                elif self.wait(self.result_card, '签到奖励'):
                    return '签到成功'
                else:
                    self.get_page_screenshot()
                    self.logger.error('签到异常')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('签到操作异常')
            raise e


# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/12 19:19
# Author:xiaobin
# File:sign_in_page.py
# Software:PyCharm

import random
from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


class SignInPage(AppBasePage, BaseCase):
    name = '签到功能'

    # 签到按钮
    sign_in_btn = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_tv')

    # 选择第1张签到抽奖卡片
    draw_card1 = (MobileBy.XPATH, '//android.widget.RelativeLayout[1]/android.widget.RelativeLayout')

    # 选择第2张签到抽奖卡片
    draw_card2 = (MobileBy.XPATH, '//android.widget.RelativeLayout[2]/android.widget.RelativeLayout')

    # 选择第3张签到抽奖卡片
    draw_card3 = (MobileBy.XPATH, '//android.widget.RelativeLayout[3]/android.widget.RelativeLayout')

    # 抽奖结果
    result_card = (MobileBy.XPATH, '//android.widget.TextView[@text="恭喜你获得"]')

    # 随机函数获取签到奖励
    draw_card = [draw_card1, draw_card2, draw_card3]
    n = random.choice(draw_card)

    def sign_in(self):
        """
        点击签到
        :return:
        """
        self.wait_element_is_visible(self.sign_in_btn, '签到按钮').click()

    def raffle(self):
        """
        卡片抽奖
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/signature_reverse_cards_front_iv'):
            self.wait_element_is_visible(self.n, '随机选择一张卡片').click()
            try:
                if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="恭喜你获得"]'):
                    self.click_location(540, 400)
                    toast = self.get_toast_msg()
                    return toast
                else:
                    self.get_page_screenshot()
                    self.logger.error('签到奖励获取异常')
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error('抽奖操作异常')
                raise e
        else:
            self.get_page_screenshot()
            self.logger.error('账号已签到')

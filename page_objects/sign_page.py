# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: sign_page.py
# @Author: Test-hejunrong
# @Time: 2023/9/12 19:19

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage

class SignPage(AppBasePage, BaseCase):
    name = '签到功能'

    # 首页签到按钮
    sign_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/upper_layer_iv").instance(0)')

    # 明天见
    close_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_reward_anim_close_tv')

    # 去看看
    sign_info_loc = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_reward_anim_confirm_tv')

    # 实名认证内容
    realname_content_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_content_tv')

    # 以后再说
    later_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("以后再说")')

    def sign_in(self):
        """
        签到
        :return:
        """
        self.wait_element_is_visible(self.sign_btn_loc, '点击首页签到按钮').click()
        try:
            # 签到失败
            if self.wait(MobileBy.XPATH, '//*[@class="android.widget.Toast"]', 5):
                text = self.get_toast_msg()
                return text
            # 签到成功
            elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("明天见")'):
                text = '签到成功'
                self.wait_element_is_visible(self.close_btn_loc, "关闭弹窗").click()
                return text
            # 签到失败
            elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("你已经连续签到")'):
                text = '账号已签到'
                return text
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_content_tv'):
                text = self.wait_element_is_visible(self.realname_content_loc, "实名认证内容").get_text()
                self.wait_element_is_visible(self.later_btn_loc, "以后再说").click()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('签到页面异常')
                return None
        except Exception as e:
            self.get_page_screenshot()
            raise e

# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/14 16:01
# Author:xiaobin
# File:settings_page.py
# Software:PyCharm
from appium.webdriver.common.mobileby import MobileBy

from page_objects.base_page import AppBasePage


class SettingsPage(AppBasePage):
    name = '设置页面'

    # 退出按钮
    loginout_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="退出登录"]')

    # 确认退出登录
    confirm_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn')


    def logout(self):
        """
        退出登录
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="退出登录"]'):
                self.wait_element_is_visible(self.loginout_btn_loc, '退出登录').click()
                self.wait_element_is_visible(self.confirm_btn_loc, '确认退出按钮').click()
                self.logger.info('退出登录成功')
            else:
                self.logger.info('当前处于未登录状态')
        except Exception as e:
            self.get_page_screenshot()
            raise e
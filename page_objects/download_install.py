# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: download_install.py
# @Author:hejunrong
# @Time : 2023/10/17 9:52

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from appium.webdriver.common.touch_action import TouchAction


class DownloadInstall(AppBasePage, BaseCase):
    name = '下载安装'

    # 顶部游戏详情页导航栏
    details_loc = (MobileBy.XPATH, '//android.widget.HorizontalScrollView/android.widget.LinearLayout/android.widget.TextView[1]')

    # 详情页下载按钮
    details_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_tv')

    # 角色详情页下载按钮
    role_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_download_state_tv')

    # 个人中心下载按钮
    center_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/mine_download_tv')

    # 云试玩清晰度按钮
    definition_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_game_floating_definition_fl')

    # 云试玩下载按钮
    cloud_download_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/cloud_game_floating_download_fl')

    # 前往安装按钮
    go_to_install = (MobileBy.ID,'com.smwl.x7market:id/go_to_install_tv')

    # 安装/打开按钮
    install_btn_loc1 = (MobileBy.XPATH, '//android.view.ViewGroup[1]/android.widget.TextView[4]')
    install_btn_loc2 = (MobileBy.XPATH, '//android.view.ViewGroup[2]/android.widget.TextView[4]')
    install_btn_loc3 = (MobileBy.XPATH, '//android.view.ViewGroup[3]/android.widget.TextView[4]')

    # 下载操作按钮
    download_operation_btn_loc = (MobileBy.XPATH, '//android.view.ViewGroup[1]/android.widget.LinearLayout')

    # 取消下载按钮
    cancel_download_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="取消下载"]')

    # 确认取消按钮
    confirm_cancel_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="确认取消"]')

    # 暂停下载按钮
    pause_download_loc = (MobileBy.ID, 'com.smwl.x7market:id/right_downLoad_tv')

    # 未下载游戏文本
    not_download_loc = (MobileBy.ID, 'com.smwl.x7market:id/no_data_tv')

    # 我知道了
    know_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/tv_I_know')

    # 确定按钮
    confirm_btn_loc = (MobileBy.XPATH,'//android.widget.TextView[@text="确定"]')

    # 允许按钮（红米K20 PRO）
    allow_btn_loc = (MobileBy.ID, 'android:id/button2')

    # 继续安装（红米K20 PRO）
    continue_install_redmi = (MobileBy.XPATH, '//android.widget.TextView[contains(@text,"继续")]')

    # 完成按钮（红米K20 PRO）
    finish_btn_loc = (MobileBy.ID, 'com.miui.packageinstaller:id/start_button')

    # 记住选择（红米K20 PRO）
    remember_btn_loc = (MobileBy.ID, 'com.miui.packageinstaller:id/cb_do_show_again')

    game1 = (MobileBy.XPATH, '//android.widget.TextView[@text="古剑世界"]')
    game2 = (MobileBy.XPATH, '//android.widget.TextView[@text="屠龙破晓"]')
    game3 = (MobileBy.XPATH, '//android.widget.TextView[@text="宠物猎人"]')
    game4 = (MobileBy.XPATH, '//android.widget.TextView[@text="洋葱骑士团"]')

    uninstall_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="卸载"]')
    uninstall_btn_loc2 = (MobileBy.ID, 'android:id/button1')

    finish_btn_loc2 = (MobileBy.XPATH, '//android.widget.TextView[@text="完成"]')

    def details_download(self):
        """
        游戏详情页下载功能
        :return:
        """
        self.wait_element_is_visible(self.details_download_btn_loc, '点击下载').click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('移动数据下载')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                return self.get_toast_msg()
            else:
                self.logger.info('WIFI网络下载')
                raise e

    def role_download(self):
        """
        角色详情页下载功能
        :return:
        """
        self.wait_element_is_visible(self.role_download_btn_loc, '点击下载').click()
        try:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('移动数据下载')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
            else:
                self.logger.info('WIFI网络下载')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def center_download(self):
        """
        个人中心下载功能
        :return:
        """
        self.wait_element_is_visible(self.center_download_btn_loc, '点击下载').click()
        try:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('移动数据下载')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
            else:
                self.logger.info('WIFI网络下载')
        except Exception as e:
            raise e

    def cloud_download(self):
        """
        云试玩下载功能
        :return:
        """
        self.wait_element_is_visible(self.definition_btn_loc, '查看清晰度').click()
        self.wait_element_is_visible(self.cloud_download_btn_loc, '点击下载').click()
        try:
            toast = self.get_toast_msg()
            while True:
                if self.wait(MobileBy.ID,'com.smwl.x7market:id/title_tv'):
                    break
                else:
                    continue
            self.wait_element_is_visible(self.go_to_install, '前往安装').click()
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('移动数据下载')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                toast = self.get_toast_msg()
                while True:
                    if self.wait(MobileBy.ID, 'com.smwl.x7market:id/title_tv'):
                        break
                    else:
                        continue
                self.wait_element_is_visible(self.go_to_install, '前往安装').click()
                return toast
            else:
                self.logger.info('WIFI网络下载')
                raise e

    def game_install_redmi(self):
        """
        游戏安装（红米K20 PRO）
        :return:
        """
        while True:
            if self.wait(MobileBy.XPATH, '//*[@text="是否允许「小7手游」安装应用？"]'):
                break
            else:
                continue
        self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
        if self.wait(MobileBy.XPATH, '//*[contains(@text,"继续")]'):
            self.wait_element_is_visible(self.continue_install_redmi, '继续安装').click()
        else:
            self.get_page_screenshot()
            self.logger.error("游戏安装页面异常")

    def install_result_redmi(self):
        """
        安装结果（红米K20 PRO）
        :return:
        """
        while True:
            if self.wait(MobileBy.ID, 'com.miui.packageinstaller:id/start_button'):
                self.logger.info('安装成功')
                break
            else:
                continue
        text = self.wait_element_is_visible(self.finish_btn_loc, '获取控件文本').get_text()
        self.delay(1)
        self.wait_element_is_visible(self.finish_btn_loc, '完成').click()
        return text

    def download_result(self):
        """
        查看游戏下载情况
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//*[@text="古剑世界"]') and self.wait(MobileBy.XPATH, '//*[@text="屠龙破晓-新征程"]') and self.wait(MobileBy.XPATH, '//*[@text="宠物猎人"]') and self.wait(MobileBy.XPATH, '//*[@text="洋葱骑士团"]'):
                text1 = self.wait_element_is_visible(self.install_btn_loc1, '获取按钮控件文本').get_text()
                text2 = self.wait_element_is_visible(self.install_btn_loc2, '获取按钮控件文本').get_text()
                text3 = self.wait_element_is_visible(self.install_btn_loc3, '获取按钮控件文本').get_text()
                text4 = self.wait_element_is_visible(self.install_btn_loc3, '获取按钮控件文本').get_text()
                self.logger.info('游戏已安装')
                return text1,text2,text3,text4
            else:
                self.get_page_screenshot()
                self.logger.error('游戏安装失败')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def cancer_download(self):
        """
        取消下载游戏
        :return:
        """
        self.click_location(955,485)
        self.wait_element_is_visible(self.download_operation_btn_loc, '点击下载操作管理').click()
        self.wait_element_is_visible(self.cancel_download_btn_loc, '点击取消下载').click()
        self.wait_element_is_visible(self.confirm_cancel_btn_loc, '点击确认取消').click()
        text = self.wait_element_is_visible(self.not_download_loc, '获取按钮控件文本').get_text()
        return text

    def uninstall_game_redmi(self,x1, y1):
        """
        卸载手机已安装的游戏
        :param x1: 长按x坐标
        :param y1: 长按y坐标
        :return:
        """
        while True:
            try:
                # 在消息坐标上长按
                action = TouchAction(self.driver)
                action.long_press(x=x1, y=y1, duration=2000).perform()
                # 等待一段时间以确保长按操作完成
                self.delay(1)
                if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="完成"]'):
                    break
                else:
                    continue
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error('长按时发生异常')
                raise e

        self.wait_element_is_visible(self.game1, '勾选游戏1').click()
        self.wait_element_is_visible(self.game2, '勾选游戏2').click()
        self.wait_element_is_visible(self.game3, '勾选游戏3').click()
        self.wait_element_is_visible(self.game4, '勾选游戏4').click()
        self.wait_element_is_visible(self.uninstall_btn_loc, '卸载').click()
        if self.wait(MobileBy.ID,'com.miui.home:id/uninstall_dialog'):
            self.wait_element_is_visible(self.uninstall_btn_loc2,'确认卸载').click()
            self.wait_element_is_visible(self.finish_btn_loc2,'完成').click()
        else:
            self.get_page_screenshot()
            self.wait_element_is_visible(self.finish_btn_loc2, '完成').click()
            self.logger.error('卸载的游戏不存在')

    def check_uninstall(self):
        """
        判断游戏是否下载成功
        :return:
        """
        if self.wait(MobileBy.XPATH, '//*[@text="古剑世界"]') or self.wait(MobileBy.XPATH, '//*[@text="屠龙破晓-新征程"]') or self.wait(MobileBy.XPATH, '//*[@text="宠物猎人"]') or self.wait(MobileBy.XPATH, '//*[@text="洋葱骑士团"]'):
            return False
        else:
            return True

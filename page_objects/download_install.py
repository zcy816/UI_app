# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: download_install.py
# @Author:hejunrong
# @Time : 2023/10/17 9:52

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage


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

    # 不再提醒
    never_remind_loc = (MobileBy.ID,'com.smwl.x7market:id/cb_no_prompt')

    # 我知道了
    know_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/tv_I_know')

    # 确定按钮
    confirm_btn_loc = (MobileBy.XPATH,'//android.widget.TextView[@text="确定"]')

    # 继续安装（荣耀10Lite）
    continue_install_huawei = (MobileBy.ID, 'com.huawei.appmarket:id/hidden_card_install_button_continue')

    # 安装成功（荣耀10Lite）
    installed_success_huawei = (MobileBy.ID, 'com.huawei.appmarket:id/install_confirm_normal_loading_text')

    # 允许按钮（红米K20 PRO）
    allow_btn_loc = (MobileBy.ID, 'android:id/button2')

    # 继续安装（红米K20 PRO）
    continue_install_redmi = (MobileBy.XPATH, '//android.widget.TextView[contains(@text,"继续")]')

    # 完成按钮（红米K20 PRO）
    finish_btn_loc = (MobileBy.ID, 'com.miui.packageinstaller:id/start_button')

    def details_download(self):
        """
        游戏详情页下载功能
        :return:
        """
        self.wait_element_is_visible(self.details_download_btn_loc, '点击下载').click()
        try:
            toast = self.get_toast_msg()
            self.logger.info(toast)
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('流量提醒弹窗正常')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                return self.get_toast_msg()
            else:
                self.logger.info('WIFI网络，无设备弹窗')
                raise e

    def role_download(self):
        """
        角色详情页下载功能
        :return:
        """
        self.wait_element_is_visible(self.role_download_btn_loc, '点击下载').click()
        try:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('流量提醒弹窗正常')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
            else:
                self.logger.info('WIFI网络，无设备弹窗')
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
            toast = self.get_toast_msg()
            self.logger.info(toast)
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('流量提醒弹窗正常')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                return self.get_toast_msg()
            else:
                self.logger.info('WIFI网络，无设备弹窗')
                raise e

    def cloud_download(self):
        """
        云试玩下载功能
        :return:
        """
        self.wait_element_is_visible(self.cloud_download_btn_loc, '点击下载').click()
        try:
            toast = self.get_toast_msg()
            self.logger.info(toast)
            if self.wait(MobileBy.ID,'com.smwl.x7market:id/title_tv'):
                self.wait_element_is_visible(self.go_to_install,'前往安装').click()
            else:
                self.get_page_screenshot()
                self.logger.error('游戏安装弹窗异常')
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('流量提醒弹窗正常')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                toast = self.get_toast_msg()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/title_tv'):
                    self.wait_element_is_visible(self.go_to_install, '前往安装').click()
                else:
                    self.get_page_screenshot()
                    self.logger.error('游戏安装弹窗异常')
                return toast
            else:
                self.logger.info('WIFI网络，无设备弹窗')
                raise e

    def game_install_huawei(self):
        """
        游戏安装（荣耀10Lite）
        :return:
        """
        self.delay(30)
        self.wait_element_is_visible(self.continue_install_huawei, '继续安装').click()
        try:
            self.delay(30)
            if self.wait(MobileBy.ID, 'com.huawei.appmarket:id/install_confirm_status_left_icon'):
                text = self.wait_element_is_visible(self.installed_success_huawei, '获取控件文本').get_text()
                self.logger.info('安装成功')
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('安装失败')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def game_install_redmi(self):
        """
        游戏安装（红米K20 PRO）
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//*[@text="是否允许「小7手游」安装应用？"]'):
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
            else:
                pass
            self.delay(5)
            self.wait_element_is_visible(self.continue_install_redmi, '继续安装').click()
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def install_result_redmi(self):
        """
        安装结果（红米K20 PRO）
        :return:
        """
        if self.wait(MobileBy.ID, 'com.miui.packageinstaller:id/start_button'):
            text = self.wait_element_is_visible(self.finish_btn_loc, '获取控件文本').get_text()
            self.logger.info('安装成功')
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('安装失败')

    def download_result(self):
        """
        查看游戏下载情况
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//*[@text="古剑世界"]') and self.wait(MobileBy.XPATH, '//*[@text="屠龙破晓-新征程"]') and self.wait(MobileBy.XPATH, '//*[@text="小鸡符文战争"]') and self.wait(MobileBy.XPATH, '//*[@text="洋葱骑士团"]'):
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

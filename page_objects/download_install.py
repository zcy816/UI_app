# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: download_install.py
# @Author: Test-hejunrong
# @Time: 2023/10/17 9:52

from common.base_case import BaseCase
from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
import subprocess


class DownloadInstall(AppBasePage, BaseCase):
    name = '下载安装'

    # 详情页下载按钮
    details_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_tv')

    # 角色详情页下载按钮
    role_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_download_state_tv')

    # 个人中心下载按钮
    center_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/mine_download_tv')

    # 云试玩清晰度按钮
    definition_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_game_floating_definition_fl')

    # 云试玩下载按钮
    cloud_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_game_floating_download_fl')

    # 前往安装按钮
    go_to_install = (MobileBy.ID, 'com.smwl.x7market:id/go_to_install_tv')

    # 确定按钮
    confirm_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="确定"]')

    # 允许按钮（MIUI）
    allow_btn_loc = (MobileBy.ID, 'android:id/button2')

    # 继续安装（MIUI）
    continue_install = (MobileBy.XPATH, '//android.widget.TextView[contains(@text,"继续")]')

    # 完成按钮（MIUI）
    finish_instal = (MobileBy.ID, 'com.miui.packageinstaller:id/start_button')

    # 安装按钮（系统）
    install_btn_loc = (MobileBy.ID, 'android:id/button1')

    # 完成按钮（系统）
    finish_btn_loc = (MobileBy.ID, 'android:id/button2')

    # 卸载按钮
    uninstall_btn_loc = (MobileBy.XPATH, '//android.widget.TextView[@text="卸载"]')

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
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                toast = self.get_toast_msg()
                self.logger.info('移动数据下载')
                return toast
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
            toast = self.get_toast_text()
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                toast = self.get_toast_msg()
                self.logger.info('移动数据下载')
                return toast
            else:
                self.logger.info('WIFI网络下载')
                raise e

    def center_download(self):
        """
        个人中心下载功能
        :return:
        """
        self.wait_element_is_visible(self.center_download_btn_loc, '点击下载').click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                toast = self.get_toast_msg()
                self.logger.info('移动数据下载')
                return toast
            else:
                self.logger.info('WIFI网络下载')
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
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/title_tv', 30):
                self.wait_element_is_visible(self.go_to_install, '前往安装').click()
                return toast
            else:
                self.get_page_screenshot()
                self.logger.error('云试玩安装弹窗异常')
        except Exception as e:
            if self.wait(MobileBy.XPATH, '//*[@text="小7温馨提示"]'):
                self.logger.info('移动数据下载')
                self.wait_element_is_visible(self.confirm_btn_loc, '确认流量下载').click()
                toast = self.get_toast_msg()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/title_tv', 30):
                    self.wait_element_is_visible(self.go_to_install, '前往安装').click()
                    return toast
                else:
                    self.get_page_screenshot()
                    self.logger.error('云试玩安装弹窗异常')
            else:
                self.logger.info('WIFI网络下载')
                raise e

    def game_install(self, time):
        """
        游戏安装（MIUI）
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//*[@text="是否允许「小7手游」安装应用？"]', timeout=time):
                self.wait_element_is_visible(self.allow_btn_loc, '允许').click()
                if self.wait(MobileBy.XPATH, '//*[contains(@text,"继续")]', timeout=time):
                    self.wait_element_is_visible(self.continue_install, '继续安装').click()
                else:
                    self.get_page_screenshot()
                    self.logger.error("游戏安装页面异常")
            elif self.wait(MobileBy.XPATH, '//*[contains(@text,"继续")]'):
                self.logger.info('已默认允许小7手游安装应用')
                self.wait_element_is_visible(self.continue_install, '继续安装').click()
            else:
                self.get_page_screenshot()
                self.logger.error("游戏安装页面异常")
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def install_result(self):
        """
        安装结果（MIUI）
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.miui.packageinstaller:id/start_button', 30):
                text = self.wait_element_is_visible(self.finish_instal, '获取控件文本').get_text()
                self.logger.info('安装成功')
                self.wait_element_is_visible(self.finish_instal, '完成').click()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error("游戏安装失败")
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def app_install(self, time):
        """
        游戏安装（系统）
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'android:id/alertTitle', timeout=time):
                self.wait_element_is_visible(self.install_btn_loc, '安装').click()
            else:
                self.get_page_screenshot()
                self.logger.error("游戏安装页面异常")
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def app_result(self):
        """
        安装结果（系统）
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.android.packageinstaller:id/install_success', 30):
                text = self.wait_element_is_visible(self.finish_btn_loc, '获取控件文本').get_text()
                self.logger.info('安装成功')
                self.wait_element_is_visible(self.finish_btn_loc, '完成').click()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error("游戏安装失败")
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def uninstall_game(self, package_name):
        """
        卸载游戏
        :param package_name
        :return:
        """
        command = ["adb", "uninstall", package_name]
        process = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        stdout = process.stdout
        stderr = process.stderr

        if process.returncode == 0:
            self.logger.info(f"\n===============成功卸载游戏：{package_name}===============")
        else:
            self.get_page_screenshot()
            self.logger.error(f"\n===============卸载游戏失败：{package_name}===============")
            self.logger.error(stderr)
        return stdout, stderr

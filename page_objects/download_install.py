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

    # 我知道了
    know_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/tv_I_know')

    # MIUI允许
    miui_allow_btn = (MobileBy.XPATH, '//android.widget.Button[@text="允许"]')
    # MIUI继续安装
    miui_continue_install = (MobileBy.XPATH, '//android.widget.TextView[contains(@text,"继续")]')
    # MIUI完成安装
    miui_finish_install = (MobileBy.ID, 'com.miui.packageinstaller:id/start_button')
    # MIUI安装按钮
    miui_install_btn = (MobileBy.XPATH, '//android.widget.Button[@text="安装"]')
    # MIUI/vivo完成按钮
    finish_btn_loc = (MobileBy.XPATH, '//android.widget.Button[@text="完成"]')

    # OPPO完成按钮
    oppo_finish_btn = (MobileBy.ID, 'com.android.packageinstaller:id/done_button')
    # OPPO继续安装
    oppo_continue_install = (MobileBy.ID, 'com.oplus.appdetail:id/view_bottom_guide_continue_install_btn')

    # vivo继续安装
    vivo_continue_install = (MobileBy.XPATH, '//android.widget.Button[@text="继续安装"]')

    def details_download(self):
        """
        游戏详情页下载功能
        :return:
        """
        self.wait_element_is_visible(self.details_download_btn_loc, '点击下载').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_installation_guid_title'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()

    def role_download(self):
        """
        角色详情页下载功能
        :return:
        """
        self.wait_element_is_visible(self.role_download_btn_loc, '点击下载').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_installation_guid_title'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()

    def center_download(self):
        """
        个人中心下载功能
        :return:
        """
        self.wait_element_is_visible(self.center_download_btn_loc, '点击下载').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_installation_guid_title'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()

    def cloud_download(self):
        """
        云试玩下载功能
        :return:
        """
        self.wait_element_is_visible(self.definition_btn_loc, '查看清晰度').click()
        self.wait_element_is_visible(self.cloud_download_btn_loc, '点击下载').click()
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/title_tv', 30):
                self.wait_element_is_visible(self.go_to_install, '前往安装').click()
            else:
                self.get_page_screenshot()
                self.logger.error('云试玩安装弹窗异常')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def app_install(self, timeout):
        """
        根据手机品牌执行不同的安装流程。
        :param timeout: 安装等待的最大时间
        :return: 安装结果的文本描述
        """
        brand = self.get_phone_brand()
        try:
            if brand == "xiaomi" or "redmi":
                text = self.install_for_xiaomi(timeout)
                return text
            elif brand == "vivo":
                text = self.install_for_vivo(timeout)
                return text
            elif brand == "oppo":
                text = self.install_for_oppo(timeout)
                return text
            else:
                self.logger.error(f'不支持的手机品牌：{brand}')
                return None
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(f"安装过程中发生异常：{e}")
            return None

    def install_for_xiaomi(self, timeout):
        """
        小米手机安装
        :param timeout:
        :return:
        """
        try:
            if self.wait(MobileBy.XPATH, '//android.widget.Button[@text="安装"]', timeout):
                self.wait_element_is_visible(self.miui_install_btn, '安装').click()
                if self.wait(MobileBy.ID, 'com.android.packageinstaller:id/install_success', timeout):
                    text = self.wait_element_is_visible(self.finish_btn_loc, '获取控件文本').get_text()
                    self.wait_element_is_visible(self.finish_btn_loc, '完成').click()
                    return text
                else:
                    return None
            elif self.wait(MobileBy.XPATH, '//*[@text="是否允许「小7手游」安装应用？"]', timeout):
                self.wait_element_is_visible(self.miui_allow_btn, '允许').click()
                if self.wait(MobileBy.XPATH, '//*[contains(@text,"继续")]', timeout):
                    self.wait_element_is_visible(self.miui_continue_install, '继续安装').click()
                    if self.wait(MobileBy.ID, 'com.miui.packageinstaller:id/start_button', timeout):
                        text = self.wait_element_is_visible(self.miui_finish_install, '获取控件文本').get_text()
                        self.wait_element_is_visible(self.miui_finish_install, '完成').click()
                        return text
                else:
                    self.get_page_screenshot()
                    self.logger.error("游戏安装页面异常")
            elif self.wait(MobileBy.XPATH, '//*[contains(@text,"继续")]', timeout):
                self.logger.info('已默认允许小7手游安装应用')
                self.wait_element_is_visible(self.miui_continue_install, '继续安装').click()
                if self.wait(MobileBy.ID, 'com.miui.packageinstaller:id/start_button', timeout):
                    text = self.wait_element_is_visible(self.miui_finish_install, '获取控件文本').get_text()
                    self.wait_element_is_visible(self.miui_finish_install, '完成').click()
                    return text
            else:
                self.get_page_screenshot()
                self.logger.error("游戏安装页面异常")
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def install_for_oppo(self, timeout):
        """
        oppo手机安装
        :param timeout:
        :return:
        """
        try:
            self.system_allow_permission()
            if self.wait(MobileBy.XPATH, '//android.widget.Button[@text="继续安装"]'):
                self.delay(5)
                self.wait_element_is_visible(self.oppo_continue_install, '继续安装').click()
                if self.wait(MobileBy.ID, 'com.android.packageinstaller:id/center_text', timeout):
                    text = self.wait_element_is_visible(self.oppo_finish_btn, '获取控件文本').get_text()
                    self.wait_element_is_visible(self.oppo_finish_btn, '完成').click()
                    return text
            else:
                self.get_page_screenshot()
                self.logger.error("游戏安装页面异常")
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def install_for_vivo(self, timeout):
        """
        vivo手机安装
        :param self:
        :param timeout:
        :return:
        """
        self.system_allow_permission()
        try:
            if self.wait(MobileBy.XPATH, '//android.widget.Button[@text="继续安装"]', timeout):
                self.wait_element_is_visible(self.vivo_continue_install, '继续安装').click()
                if self.wait(MobileBy.XPATH, '//android.widget.TextView[@text="安装完成"]', timeout):
                    text = self.wait_element_is_visible(self.finish_btn_loc, '获取控件文本').get_text()
                    self.wait_element_is_visible(self.finish_btn_loc, '完成').click()
                    return text
            else:
                self.get_page_screenshot()
                self.logger.error("游戏安装页面异常")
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

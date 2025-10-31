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
    details_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_progressBar')
    details_download_btn_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_cloud_progress')

    # 个人中心下载按钮
    center_download_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("下载").instance(0)')

    # 云试玩清晰度按钮
    definition_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_game_floating_definition_fl')

    # 云试玩下载按钮
    cloud_download_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/cloud_game_floating_download_fl')

    # 前往安装按钮
    go_to_install = (MobileBy.ID, 'com.smwl.x7market:id/go_to_install_tv')

    # 我知道了
    know_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我知道了")')

    # 安装按钮
    install_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("安装")')

    # 完成按钮
    finish_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("完成")')

    # 安装完成文本
    finish_text_Loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("安装完成")')

    # OPPO/vivo继续安装
    continue_install_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("继续安装")')

    def details_download(self):
        """
        游戏详情页下载功能
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_progressBar'):
                self.wait_element_is_visible(self.details_download_btn_loc, '点击下载').click()
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_cloud_progress'):
                self.wait_element_is_visible(self.details_download_btn_loc2, '点击下载').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tv_installation_guid_title'):
                self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
        except Exception as e:
            self.get_page_screenshot()
            self.logger.info('游戏详情页下载异常')
            raise e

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
        self.delay(1)
        self.wait_element_is_visible(self.cloud_download_btn_loc, '点击下载').click()
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/title_tv', 300):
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
        brand = AppBasePage.get_phone_brand(self.udid)
        try:
            if brand in ["xiaomi", "redmi"]:
                text = self.install_for_xiaomi(timeout)
                return text
            elif brand in ["oppo", "vivo"]:
                text = self.install_for_oppo_vivo(timeout)
                return text
            elif brand == "sony":
                text = self.install_for_general(timeout)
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
        小米手机MIUI优化安装
        :param timeout:
        :return:
        """
        self.system_allow_permission()
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("继续安装")', timeout):
                self.wait_element_is_visible(self.continue_install_loc, '继续安装').click()
                if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("完成")', timeout):
                    text = self.wait_element_is_visible(self.finish_btn_loc, '获取控件文本').get_text()
                    self.wait_element_is_visible(self.finish_btn_loc, '完成').click()
                    return text
                else:
                    return None
            else:
                self.get_page_screenshot()
                self.logger.error("游戏安装页面异常")
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def install_for_general(self, timeout):
        """
        通用安装：索尼直接调用，小米手机需要关闭MIUI优化
        :param timeout:
        :return:
        """
        self.system_allow_permission()
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("安装")', timeout):
                self.wait_element_is_visible(self.install_btn_loc, '安装').click()
                if self.wait(MobileBy.ID, 'com.android.packageinstaller:id/install_success', timeout):
                    text = self.wait_element_is_visible(self.finish_btn_loc, '获取控件文本').get_text()
                    self.wait_element_is_visible(self.finish_btn_loc, '完成').click()
                    return text
                else:
                    return None
            else:
                self.get_page_screenshot()
                self.logger.error("游戏安装页面异常")
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def install_for_oppo_vivo(self, timeout):
        """
        OPPO/vivo手机安装
        :param timeout:
        :return:
        """
        self.system_allow_permission()
        try:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("继续安装")', timeout):
                self.delay(10)
                self.wait_element_is_visible(self.continue_install_loc, '继续安装').click()
                if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("安装完成")', timeout):
                    text = self.wait_element_is_visible(self.finish_text_Loc, '获取控件文本').get_text()
                    self.return_desktop()
                    return text
            else:
                self.get_page_screenshot()
                self.logger.error("游戏安装失败")
                return None
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def uninstall_game(self, package_name):
        """
        卸载游戏
        :param package_name
        :return:
        """
        udid = self.udid
        command = ["adb", "-s", udid, "uninstall", package_name]
        try:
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
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(f"卸载游戏时发生异常：{e}")
            return None, str(e)

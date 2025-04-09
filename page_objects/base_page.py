# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/6 17:17
# Author:Test-hejunrong
# File:base_page.py
# Software:PyCharm

import os
import re
import time
import subprocess
import settings
from common import logger
from datetime import datetime
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from appium.webdriver.webdriver import WebDriver
from appium.webdriver.common.mobileby import MobileBy
from appium.webdriver.common.touch_action import TouchAction
# import pytesseract
# from PIL import Image


class BasePage:
    """
    页面类的基类
    1、定位 等待 - 定位
    2、点击 等待 - 定位 - 点击
    3、输入 等待 - 定位 - 输入
    4、获取元素文本 等待 - 定位 - 获取文本
    5、获取属性 等待 - 定位 - 获取属性
    6、窗口切换
    7、失败截图

    等待是显示等待结合 time.sleep
    需要有日志
    需要链式编程
    """

    name = 'base页面'
    logger = logger
    settings = settings

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.element = None
        self.locator = None
        self.action = ''

    def delay(self, num):
        """
        延迟num秒，可以是浮点数 1表示1秒 0.5表示0.5秒
        :param num:
        :return:
        """
        time.sleep(num)
        return self

    def wait_element_is_visible(self, locator, action='', **kwargs):
        """
        等待元素可见,渲染出来
        :param locator: 定位信息 tuple(by, exp)
        :param action: 操作说明 str
        :param kwargs: timeout, poll_frequency
        :return:
        """
        self.locator = locator
        self.action = action
        try:
            timeout = kwargs.get('timeout', self.settings.DEFAULT_TIMEOUT)
            poll_frequency = kwargs.get('poll_frequency', 0.1)
            self.element = WebDriverWait(self.driver, timeout, poll_frequency).until(
                EC.visibility_of_element_located(locator)
            )
        except Exception as e:
            # 失败保存当前截图
            self.get_page_screenshot()
            # 记录日志
            self.logger.error(
                '在{}，{}操作的时候，等待{}元素可见【失败】'.format(self.name, self.action, self.locator)
            )
            raise e
        else:
            self.logger.info(
                '在{}，{}操作的时候，等待{}元素可见【成功】'.format(self.name, action, locator)
            )
            return self

    def wait_element_is_visible_without_log(self, locator, action='', **kwargs):
        """
        等待元素可见,渲染出来，不记录截图和日志
        :param locator: 定位信息 tuple(by, exp)
        :param action: 操作说明 str
        :param kwargs: timeout, poll_frequency
        :return:
        """
        self.locator = locator
        self.action = action
        try:
            timeout = kwargs.get('timeout', self.settings.DEFAULT_TIMEOUT)
            poll_frequency = kwargs.get('poll_frequency', 0.1)
            self.element = WebDriverWait(self.driver, timeout, poll_frequency).until(
                EC.visibility_of_element_located(locator)
            )
        except Exception as e:
            # 失败不保存当前截图
            # 不记录日志
            raise e
        else:
            return self

    def wait_element_is_presence(self, locator, action='', **kwargs):
        """
        等待元素在dom树中出现
        :param locator:
        :param action:
        :param kwargs:
        :return:
        """
        self.locator = locator
        self.action = action
        try:
            timeout = kwargs.get('timeout', self.settings.DEFAULT_TIMEOUT)
            poll_frequency = kwargs.get('poll_frequency', 0.1)
            self.element = WebDriverWait(self.driver, timeout, poll_frequency).until(
                EC.presence_of_element_located(locator))
        except Exception as e:
            # 失败保存当前截图
            self.get_page_screenshot()
            # 记录日志
            self.logger.error(
                '在{}，{}操作的时候，等待{}元素可见【失败】'.format(self.name, action, locator)
            )
            raise e
        else:
            self.logger.info(
                '在{}，{}操作的时候，等待{}元素可见【成功】'.format(self.name, action, locator)
            )
            return self

    def wait(self, loc, value, timeout=3):
        """
        等待元素出现
        :param loc:
        :param value:
        :param timeout: 等待的最大时间，默认为3秒
        :return:
        """
        try:
            WebDriverWait(self.driver, timeout).until(lambda x: x.find_element(loc, value))
            return True
        except TimeoutException:
            return False

    def send_keys(self, content):
        """
        输入内容
        :param content:
        :return:
        """
        if self.element is None:
            raise RuntimeError('不能在wait前调用元素上的方法')

        try:
            # 先清空内容
            self.element.clear()
            self.element.send_keys(content)
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(
                '在{}, {}操作的时候，对{}元素输入{}【失败】'.format(self.name, self.action, self.locator, content))
            self.logger.error(e)
        else:
            self.logger.info(
                '在{}, {}操作的时候，对{}元素输入{}【成功】'.format(self.name, self.action, self.locator, content))
        finally:
            self.__clear_cache()

    def click(self):
        """
        点击操作
        :return:
        """
        if self.element is None:
            raise RuntimeError('不能在wait前调用元素上的方法')
        try:
            self.element.click()
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(
                '在{}，{}操作的时候，对{}元素点击【失败】'.format(self.name, self.action, self.locator)
            )
            raise e
        else:
            self.logger.info(
                '在{}，{}操作的时候，对{}元素点击【成功】'.format(self.name, self.action, self.locator)
            )
        finally:
            self.__clear_cache()

    def double_click(self):
        """
        双击操作
        :return:
        """
        if self.element is None:
            raise RuntimeError('不能在wait前调用元素上的方法')
        try:
            touch_action = TouchAction(self.driver)
            touch_action.tap(self.element).wait(100).tap(self.element).perform()
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(
                '在{}，{}操作的时候，对{}元素双击【失败】'.format(self.name, self.action, self.locator)
            )
            raise e
        else:
            self.logger.info(
                '在{}，{}操作的时候，对{}元素双击【成功】'.format(self.name, self.action, self.locator)
            )
        finally:
            self.__clear_cache()

    def get_element(self):
        if self.element is None:
            raise RuntimeError('不能在wait前调用元素上的方法')
        try:
            return self.element
        except Exception as e:
            raise e
        finally:
            self.__clear_cache()

    def get_text(self):
        """
        获取元素的text
        :return:
        """
        if self.element is None:
            raise RuntimeError('不能在wait前调用元素上的方法')
        try:
            text = self.element.text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(
                '在{}，{}操作的时候，获取{}元素的text【失败】'.format(self.name, self.action, self.locator)
            )
            raise e
        else:
            self.logger.info(
                '在{}，{}操作的时候，获取{}元素的text【成功】'.format(self.name, self.action, self.locator)
            )
            return text
        finally:
            self.__clear_cache()

    def get_attr(self, name):
        """
        获取元素的属性
        :param name:
        :return:
        """
        if self.element is None:
            raise RuntimeError('不能在wait前调用元素上的方法')
        try:
            attr = self.element.get_attribute(name)
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(
                '在{}，{}操作的时候，获取{}元素的{}属性【失败】'.format(self.name, self.action, self.locator, name)
            )
            raise e
        else:
            self.logger.info(
                '在{}，{}操作的时候，获取{}元素的text【成功】'.format(self.name, self.action, self.locator, name)
            )
            return attr
        finally:
            self.__clear_cache()

    def get_page_screenshot(self):
        """
        获取报错时的页面截图，命名规范：截图时间_xx页面_xx操作.png
        :return:
        """
        # 拼接错误截图的路径
        img_dir = self.settings.ERROR_SCREENSHOT_DIR
        img_name = f"{datetime.now().strftime('%H-%M-%S')}_{self.name}_{self.action}.png"
        img_path = os.path.join(img_dir, img_name)
        try:
            if self.driver.save_screenshot(img_path):
                self.logger.info(f'生成错误截图：{img_path} 【成功】')
            else:
                self.logger.error(f'生成错误截图：{img_path} 【失败】')
        except Exception as e:
            self.logger.error(f'生成错误截图时发生异常：{e}')
        finally:
            self.__clear_cache()

    def __clear_cache(self):
        """
        清空wait的缓存，让动作链之间相隔离
        :return:
        """
        self.element = None
        self.element = None
        self.action = ''

    def switch_to_new_window(self, handle=None, action=''):
        """
        切换到新的窗口
        :param handle:
        :param action:
        :return:
        """
        self.action = action
        try:
            if handle:
                self.driver.switch_to.window(handle)
            else:
                original_window = self.driver.current_window_handle
                for handle in self.driver.window_handles:
                    if handle != original_window:
                        self.driver.switch_to.window(handle)
                        break
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(
                '在{}，{}操作的时候，切换到窗口{}【失败】'.format(self.name, self.action, handle)
            )
            raise e
        else:
            self.logger.lnfo(
                '在{}，{}操作的时候，切换到窗口{}【成功】'.format(self.name, self.action, handle)
            )
        finally:
            self.action = ''

    def click_element_by_js(self):
        """
        通过js点击元素
        :return:
        """
        if self.element is None:
            raise RuntimeError('不能在wait方法之前调用元素上的方法')
        try:
            self.driver.execute_script('arguments[0].click()', self.element)
        except Exception as e:
            self.logger.exception(
                '在{}，{}操作的时候，切换到窗口{}【失败】'.format(self.name, self.action, self.locator)
            )
            self.get_page_screenshot()
            raise e
        else:
            self.logger.info(
                '在{}，{}操作的时候，点击元素{}【成功】'.format(self.name, self.action, self.locator)
            )
        finally:
            self.__clear_cache()


class AppBasePage(BasePage):
    name = 'app base 页面'

    def get_toast_text(self, timeout=5, poll_frequency=0.1):
        """
        从页面源码中获取所有toast消息的文本
        :param timeout: 最大等待时间
        :param poll_frequency: 轮询间隔
        :return: 所有toast消息的文本列表
        """
        end_time = time.time() + timeout
        all_toast_texts = []
        while True:
            try:
                page_source = self.driver.page_source
                matches = re.findall(r'class="android.widget.Toast" text="(.*?)"', page_source)
                if matches:
                    all_toast_texts.extend(matches)
                    text = '\n'.join(all_toast_texts)
                    self.logger.info(f'捕获到toast文本：{text}')
                    return text
                else:
                    if time.time() > end_time:
                        self.get_page_screenshot()
                        raise Exception('捕获toast超时：未找到toast文本')
                    time.sleep(poll_frequency)
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error('捕获toast文本失败')
                raise e

    def get_toast_msg(self, action='', timeout=3, poll_frequency=0.1, retries=1):
        """
        获取toast信息
        :param action: 操作描述
        :param timeout: 最大等待时间，默认3秒
        :param poll_frequency: 轮询间隔，默认0.1秒
        :param retries: 重试次数，默认1次
        :return: toast消息的文本
        """
        self.action = action
        loc = ('xpath', '//*[@class="android.widget.Toast"]')
        attempt = 0
        while attempt < retries:
            try:
                # 使用WebDriverWait进行动态等待
                toast_element = WebDriverWait(self.driver, timeout, poll_frequency).until(
                    EC.presence_of_element_located(loc)
                )
                text = toast_element.text
                self.logger.info(f'在{self.name}页面，{self.action}操作时，获取toast信息成功，toast文本：{text}')
                return text
            except Exception as e:
                self.get_page_screenshot()
                self.logger.warning(f'在{self.name}页面，{self.action}操作时，获取toast信息失败，错误信息：{e}')
                attempt += 1
                if attempt == retries:
                    self.logger.warning(f'在{self.name}页面，{self.action}操作时，获取toast信息失败，错误信息：{e}')
                    raise e

    def swipe_by_direction(self, direct='up', distance=200, duration=0, action=''):
        """
        按方向滑动
        :param direct: up、down、left、right
        :param distance: 滑动距离，像素，int
        :param duration: 滑动时间，毫秒
        :param action: 动作说明
        :return:
        """
        # 获取屏幕的尺寸
        size = self.driver.get_window_size()
        self.action = action
        start_x = size['width'] // 2
        start_y = size['height'] * 2 // 3
        direct = direct.strip().lower()
        if direct == 'up':
            end_x = start_x
            end_y = start_y - distance
        elif direct == 'down':
            end_x = start_x
            end_y = start_y + distance
        elif direct == 'left':
            end_x = start_x - distance
            end_y = start_y
        elif direct == 'right':
            end_x = start_x + distance
            end_y = start_y
        else:
            raise ValueError('请输入正确的方向')
        try:
            self.driver.swipe(start_x, start_y, end_x, end_y, duration)
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error(
                '在{}页面，{}操作的时候，向{}滑动{}像素时失败'.format(self.name, self.action, direct, distance))
            raise e
        else:
            self.logger.info(
                '在{}页面，{}操作的时候，向{}滑动{}像素时成功'.format(self.name, self.action, direct, distance))
        finally:
            self.action = ''

    def swipe_by_coordinates(self, start_x: int, start_y: int, end_x: int, end_y: int, duration: int) -> None:
        """
        按指定坐标滑动
        :param start_x: 起始x坐标
        :param start_y: 起始y坐标
        :param end_x: 结束x坐标
        :param end_y: 结束y坐标
        :param duration: 滑动时长，单位毫秒
        :return: None
        """
        action = TouchAction(self.driver)
        try:
            action.press(x=start_x, y=start_y).wait(ms=duration).move_to(x=end_x, y=end_y).release().perform()
        except Exception as e:
            self.logger.error(
                f"从坐标 ({start_x}, {start_y}) 到坐标 ({end_x}, {end_y}) 滑动失败，错误信息：{str(e)}")
            raise
        else:
            self.logger.info(f"从坐标 ({start_x}, {start_y}) 到坐标 ({end_x}, {end_y}) 滑动成功")

    def clear_message(self):
        """
        清空通知栏
        :return:
        """
        # 通知栏消息
        clear_btn_loc = (MobileBy.ID, 'com.android.systemui:id/dismiss_view')

        # 打开通知栏
        self.driver.open_notifications()
        try:
            if self.wait(MobileBy.ID, 'com.android.systemui:id/dismiss_view'):
                self.wait_element_is_visible(clear_btn_loc, '清空通知栏消息').click()
            else:
                # 关闭通知栏
                self.driver.press_keycode(4)
        except Exception as e:
            self.logger.error('通知栏清理消息异常')
            raise e

    def get_code(self):
        """
        获取短信验证码
        :return:
        """
        # 打开通知栏
        self.driver.open_notifications()
        self.delay(15)
        dx = self.driver.find_element(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("验证码用于登录")')
        code = ', '.join(re.findall(r'\d{6}', dx.text))
        self.logger.info("---- 获取到的验证码是{} ----".format(code))
        self.driver.press_keycode(4)
        return code

    def set_press_code(self, num):
        """
        通过键盘操作，仅支持安卓设备
        :return:
        """
        num = int(num)
        if num == 0:
            self.driver.press_keycode(7)
        elif num == 1:
            self.driver.press_keycode(8)
        elif num == 2:
            self.driver.press_keycode(9)
        elif num == 3:
            self.driver.press_keycode(10)
        elif num == 4:
            self.driver.press_keycode(11)
        elif num == 5:
            self.driver.press_keycode(12)
        elif num == 6:
            self.driver.press_keycode(13)
        elif num == 7:
            self.driver.press_keycode(14)
        elif num == 8:
            self.driver.press_keycode(15)
        elif num == 9:
            self.driver.press_keycode(16)
        else:
            self.logger.error('输入的数字有误')

    def swipe_to_capture_element(self, ele):
        """
        滑动捕获指定元素
        :param ele:
        :return:
        """
        action = f'滑动捕获{ele}元素'
        max_attempts = 5  # 最大尝试次数
        attempts = 0
        self.swipe_by_direction('down', action=action, duration=600, distance=500)
        while attempts < max_attempts:
            # 先找一下对应元素
            try:
                if self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{ele}").instance(0)'):
                    break
                else:
                    # 没有找到就向上滑
                    self.swipe_by_direction('up', action=action, duration=300, distance=500)
                    self.delay(1)
                    attempts += 1
            except Exception as e:
                self.logger.error('没有找到对应元素')
                raise e

    def restart_app(self):
        """
        重新启动APP，还原APP
        :return:
        """
        device_id = self.get_device_id()
        subprocess.Popen(f"adb -s {device_id} shell am force-stop com.smwl.x7market", shell=True, stdout=subprocess.PIPE).wait()
        subprocess.Popen(f"adb -s {device_id} shell am start -n com.smwl.x7market/.activity.SplashActivity", shell=True, stdout=subprocess.PIPE)
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tab_icon_iv',10):
            self.logger.info('重启APP成功')
        self.delay(2)

    def return_app(self):
        """
        返回APP，不杀死进程
        :return:
        """
        device_id = self.get_device_id()
        subprocess.Popen(f"adb -s {device_id} shell am start -n com.smwl.x7market/.activity.SplashActivity", shell=True, stdout=subprocess.PIPE).wait()
        self.delay(2)

    def return_desktop(self):
        """
        返回手机桌面
        :return:
        """
        device_id = self.get_device_id()
        subprocess.Popen(f"adb -s {device_id} shell input keyevent KEYCODE_HOME", shell=True, stdout=subprocess.PIPE).wait()
        self.delay(1)

    def return_home(self):
        """
        返回APP首页
        :return:
        """
        device_id = self.get_device_id()
        max_attempts = 5  # 最大尝试次数
        attempts = 0
        while attempts < max_attempts:
            try:
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/tab_icon_iv'):
                    break
                else:
                    subprocess.Popen(f"adb -s {device_id} shell input keyevent KEYCODE_BACK", shell=True, stdout=subprocess.PIPE).wait()
                    attempts += 1
            except Exception as e:
                self.get_page_screenshot()
                self.logger.error('返回APP首页异常')
                attempts += 1
                if attempts >= max_attempts:
                    raise e

    def return_once(self):
        """
        返回一次
        :return:
        """
        device_id = self.get_device_id()
        subprocess.Popen(f"adb -s {device_id} shell input keyevent KEYCODE_BACK", shell=True, stdout=subprocess.PIPE).wait()
        self.delay(1)

    def clear_payment_process(self):
        """
        返回APP,清除第三方支付进程
        :return:
        """
        device_id = self.get_device_id()
        subprocess.Popen(f"adb -s {device_id} shell am force-stop com.unionpay", shell=True, stdout=subprocess.PIPE).wait()
        subprocess.Popen(f"adb -s {device_id} shell am force-stop com.eg.android.AlipayGphone", shell=True, stdout=subprocess.PIPE).wait()
        subprocess.Popen(f"adb -s {device_id} shell am force-stop com.tencent.mm", shell=True, stdout=subprocess.PIPE).wait()

    def clear_share_process(self):
        """
        清除第三方分享进程
        :return:
        """
        device_id = self.get_device_id()
        subprocess.Popen(f"adb -s {device_id} shell am force-stop com.tencent.mm", shell=True, stdout=subprocess.PIPE).wait()
        subprocess.Popen(f"adb -s {device_id} shell am force-stop com.tencent.mobileqq", shell=True, stdout=subprocess.PIPE).wait()

    def clear_fastplay_process(self):
        """
        清除快玩启动器进程
        :return:
        """
        device_id = self.get_device_id()
        subprocess.Popen(f"adb -s {device_id} shell am force-stop com.smwl.auxiliary64bit", shell=True, stdout=subprocess.PIPE).wait()
        subprocess.Popen(f"adb -s {device_id} shell am force-stop com.smwl.x7market", shell=True, stdout=subprocess.PIPE).wait()

    def click_coordinates(self, x: int, y: int) -> None:
        """
        点击指定坐标
        :param x: x坐标
        :param y: y坐标
        :return: None
        """
        self.logger.info(f"开始点击坐标 ({x}, {y})")
        try:
            TouchAction(self.driver).tap(x=x, y=y).perform()
        except Exception as e:
            self.logger.error(f"点击坐标 ({x}, {y}) 失败，错误信息：{str(e)}")
            raise
        else:
            self.logger.info(f"点击坐标 ({x}, {y}) 成功")

    def click_remind_text(self):
        """
        点击提醒文本
        :return:
        """
        remind_text = (MobileBy.ID, 'com.smwl.x7market:id/item_normal_hint_tv')
        max_attempts = 3  # 最大尝试次数
        attempts = 0
        while attempts < max_attempts:
            try:
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/item_normal_hint_tv'):
                    self.wait_element_is_visible(remind_text, '提醒文本').click()
                    break
                else:
                    attempts += 1
            except Exception as e:
                self.logger.error('没有提醒文本')
                attempts += 1
                if attempts >= max_attempts:
                    raise e

    def system_allow_permission(self):
        """
        系统允许权限，兼容不同品牌设备的权限弹窗处理。
        :return:
        """
        brand = self.get_phone_brand()
        try:
            if brand in ["xiaomi", "redmi"]:
                permission_locators = [
                    (MobileBy.ID, 'com.android.permissioncontroller:id/permission_allow_button', '允许'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("仅在使用中允许")', '仅在使用中允许'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("允许").instance(0)', '允许'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("允许").instance(1)', '允许')
                ]
            elif brand in ["oppo", "vivo"]:
                permission_locators = [
                    (MobileBy.ID, 'com.android.permissioncontroller:id/permission_allow_button', '允许'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("允许")', '允许'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("允许本次安装")', '允许本次安装'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("始终允许")', '始终允许')
                ]
            elif brand == "sony":
                permission_locators = [
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("确定")', '确定'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("允许").instance(0)', '允许'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("允许").instance(1)', '允许'),
                ]
            else:
                permission_locators = [
                    (MobileBy.ID, 'com.android.permissioncontroller:id/permission_allow_button', '允许'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("仅在使用中允许")', '仅在使用中允许'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("允许本次安装")', '允许本次安装'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("始终允许")', '始终允许'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("允许").instance(0)', '允许'),
                    (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("允许").instance(1)', '允许'),
                ]
            max_attempts = 3  # 最大尝试次数
            attempts = 0
            # 检查并点击权限弹窗元素
            while attempts < max_attempts:
                element_clicked = False
                for locator in permission_locators:
                    try:
                        if self.wait_element_is_visible_without_log(locator[:2], locator[2], timeout=1):
                            self.click()
                            self.logger.info(f"点击{locator[2]}按钮成功")
                            element_clicked = True
                            break  # 点击后跳出内层循环，重新开始检查
                    except Exception:
                        continue  # 如果当前定位器点击失败，尝试下一个定位器
                if not element_clicked:
                    attempts += 1
                if attempts >= max_attempts:
                    self.logger.warning("未找到任何权限弹窗元素")
                    break  # 如果达到最大尝试次数，终止循环
        except Exception as e:
            self.logger.error(f"处理权限弹窗时发生异常：{e}")
            raise e

    @staticmethod
    def check_live_time():
        # 获取当前时间戳
        current_time = time.time()
        # 转换为北京时间
        beijing_time = time.gmtime(current_time + 8 * 3600)
        # 获取小时和分钟
        hour = beijing_time.tm_hour
        minute = beijing_time.tm_min

        # 定义直播时间范围
        morning_start_hour, morning_start_minute = 9, 30
        morning_end_hour, morning_end_minute = 12, 30
        afternoon_start_hour, afternoon_start_minute = 15, 0
        afternoon_end_hour, afternoon_end_minute = 17, 0

        # 检查当前时间是否在直播时间范围内
        if ((hour > morning_start_hour or (hour == morning_start_hour and minute >= morning_start_minute)) and
            (hour < morning_end_hour or (hour == morning_end_hour and minute <= morning_end_minute))) or \
                ((hour > afternoon_start_hour or (
                        hour == afternoon_start_hour and minute >= afternoon_start_minute)) and
                 (hour < afternoon_end_hour or (hour == afternoon_end_hour and minute <= afternoon_end_minute))):
            return True
        else:
            return False

    @staticmethod
    def get_device_id():
        try:
            # 获取连接的设备列表
            devices_output = subprocess.check_output('adb devices', shell=True).decode().strip()
            devices = [line.split()[0] for line in devices_output.splitlines() if 'device' in line and 'List' not in line]
            if not devices:
                raise Exception("没有找到连接的设备")
            # 获取第一个设备的ID
            device_id = devices[0]
            return device_id
        except Exception as e:
            print(f"获取设备信息失败: {e}")
            return None, None

    @staticmethod
    def get_uuid():
        """
        获取设备的UUID
        :return:
        """
        device_id = AppBasePage.get_device_id()
        uuid = subprocess.check_output(f'adb -s {device_id} shell getprop ro.serialno', shell=True).decode().strip()
        return uuid

    @staticmethod
    def get_version():
        """
        获取设备的安卓版本
        :return:
        """
        device_id = AppBasePage.get_device_id()
        version = subprocess.check_output(f'adb -s {device_id} shell getprop ro.build.version.release', shell=True).decode().strip()
        return version

    @staticmethod
    def get_current_package():
        """
        获取当前页面package_name
        :return:
        """
        device_id = AppBasePage.get_device_id()
        page = subprocess.check_output(f'adb -s {device_id} shell "dumpsys window | grep mCurrentFocus"', shell=True).decode()
        text = page.split('/')[0].split(' ')[-1]
        return text

    @staticmethod
    def get_current_activity():
        """
        获取当前页面activity_name
        :return:
        """
        device_id = AppBasePage.get_device_id()
        page = subprocess.check_output(f'adb -s {device_id} shell "dumpsys window | grep mCurrentFocus"', shell=True).decode()
        text = page.split('/')[1].split(' ')[0].split('.')[-1]
        return text

    @staticmethod
    def get_phone_brand():
        """
        获取手机品牌
        :return:
        """
        device_id = AppBasePage.get_device_id()
        brand = subprocess.check_output(f'adb -s {device_id} shell getprop ro.product.brand', shell=True).decode().strip().lower()
        logger.info(f"手机品牌：{brand}")
        return brand

    @staticmethod
    def get_sim_state():
        """
        获取sim卡状态
        :return:
        """
        device_id = AppBasePage.get_device_id()
        sim = subprocess.check_output(f'adb -s {device_id} shell getprop gsm.sim.state', shell=True).decode().strip().lower().split(',')[0]
        if sim == 'loaded':
            logger.info('设备手机卡已插入')
        else:
            logger.info(f'设备手机卡未插入,SIM卡状态：{sim}')
        return sim

    # def ocr_crop_and_save(self, image_path, pixel_coordinates, output_path):
    #     """
    #     ocr 指定坐标截图识别功能
    #     :param image_path: 指定图片路径
    #     :param pixel_coordinates: 需要截图的坐标,已列表传入[1,2,3,4]
    #     :param output_path: 输出存放截图的路径
    #     :return:
    #     """
    #
    #     name = self.driver.save_screenshot('./screenshots/image')
    #
    #     image_path = ''
    #     image = Image.open(image_path)
    #     cropped_image = image.crop(
    #         (pixel_coordinates[0], pixel_coordinates[1], pixel_coordinates[2], pixel_coordinates[3]))
    #     cropped_image.save(output_path)
    #     cropped_text = pytesseract.image_to_string(cropped_image)
    #     return cropped_text

# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/18 15:15
# Author:xiaobin
# File:IM_page.py
# Software:PyCharm

from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from appium.webdriver.common.touch_action import TouchAction


class Impage(AppBasePage):
    name = '群聊页面'

    # 群聊输入框
    input_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_editTextMessage_et')
    # 发送按钮
    send_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_commit_tv')
    # 撤回按钮
    back_loc = (MobileBy.XPATH, '//*[@resource-id="com.smwl.x7market:id/message_long_press_rv"]/android.view.View[2]/android.widget.TextView[1]')
    # 列表右上角操作按钮
    operate_loc = (MobileBy.ID,'com.smwl.x7market:id/act_myGroup_more_operate_iv')
    # 创建群聊
    create_group = (MobileBy.XPATH,'/hierarchy/android.widget.FrameLayout/android.widget.FrameLayout[1]/android.widget.LinearLayout/android.widget.LinearLayout[1]/android.widget.TextView')
    # 搜索群聊
    search_group = (MobileBy.XPATH,'/hierarchy/android.widget.FrameLayout/android.widget.FrameLayout[1]/android.widget.LinearLayout/android.widget.LinearLayout[2]/android.widget.TextView')

    # 立即认证
    authenticate_btn_loc = (MobileBy.XPATH, '//*[@text="立即认证"]')
    # 真实姓名
    realname_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[1]')
    # 身份证号码
    idcard_input_loc = (MobileBy.XPATH, '//android.view.View/android.widget.EditText[2]')
    # 确认提交按钮
    submission_btn_loc = (MobileBy.XPATH, '//*[@text="确认提交"]')

    def select_Im_by_name(self, name):
        """
        根据群聊名称进入指定群聊页面
        :param name:
        :return:
        """
        action = '进入{}群聊'.format(name)
        # 群名称
        loc = (MobileBy.XPATH, '//android.widget.TextView[@text="{}"]'.format(name))
        flag = True

        while flag:
            # 先滑动到群聊顶部
            # 1、先获取当前页面的xml
            page_source = self.driver.page_source
            # 2、先找一下对应群聊
            try:
                self.wait_element_is_visible(loc, action).click()
            except Exception as e:
                # 3、没有找到就向下滑
                self.swipe_by_direction('down', action = action, duration=200, distance=500)
                self.delay(1)
                # 再比较当前页面xml有没有变化
                temp = self.driver.page_source
                if page_source == temp:
                # 表示滑到群聊页面顶部
                    break
            else:
            # 如果一下子就找到了，就退出循环
                flag = False
                break

        while flag:
            # 再向上滑动
            # 1、先获取当前页面的xml
            page_source = self.driver.page_source
            try:
                self.wait_element_is_visible(loc, action).click()
            except Exception as e:
                # 3、没有找到就向上滑
                self.swipe_by_direction('up', action=action, duration=200, distance=500)
                self.delay(1)
                temp = self.driver.page_source
                if page_source == temp:
                # 表示滑到群聊页面底部
                    break
            else:
                # 如果找到了，就退出循环
                break



        # ============== 群聊天页面 ==============

    def send_messages(self, messages):
        """
        发送群聊消息
        :param messages: 消息内容
        :return:
        """
        try:
            self.wait_element_is_visible(self.input_loc, '群聊输入框').click()
            self.wait_element_is_visible(self.input_loc, '群聊输入框').send_keys(messages)
            self.wait_element_is_visible(self.send_loc, '发送消息').click()
        except Exception as e:
            self.logger.error('定位群聊输入框异常')
            self.get_page_screenshot()
            raise e

    def back_messages(self, messages):
        """
        撤回消息
        :param messages: 被撤回的消息内容
        :return:
        """
        try:
            # 被撤回的消息
            el = driver.find_element(MobileBy.XPATH, ('//android.widget.TextView[@text="{}"]'.format(messages)))
            TouchAction(driver).long_press(el).perform()
            self.delay(1)
            self.wait_element_is_visible(self.back_loc, '撤回按钮').click()
            self.logger.info('消息撤回成功')
        except Exception as e:
            self.logger.error('定位群聊输入框异常')
            self.get_page_screenshot()
            raise e


    def authentication(self):
        """
        实名认证
        :return:
        """
        try:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_user_realname_ensure_btn'):
                self.logger.info('实名认证弹窗正常')
                self.wait_element_is_visible(self.authenticate_btn_loc, '立即认证').click()
                if self.wait(MobileBy.XPATH, '//*[@text="根据国家相关法律，需要进行实名认证"]'):
                    self.wait_element_is_visible(self.realname_input_loc, '姓名').send_keys('陈铭')
                    self.wait_element_is_visible(self.idcard_input_loc, '身份证号码').send_keys('500104199807270010')
                    self.wait_element_is_visible(self.submission_btn_loc, '确认提交').click()
                    if self.wait(MobileBy.XPATH, '//*[@text="恭喜你，验证成功"]'):
                        self.logger.info('实名认证成功')
                    else:
                        self.get_page_screenshot()
                        self.logger.error('实名认证失败')
                else:
                    self.get_page_screenshot()
                    self.logger.error('实名认证页面异常')
            else:
                self.get_page_screenshot()
                self.logger.error('无需实名认证')
        except Exception as e:
            self.get_page_screenshot()
            raise e


    def create(self):
        """
        创建群聊
        :return:
        """
        self.wait_element_is_visible(self.operate_loc,'右上角操作').click()
        self.wait_element_is_visible(self.create_group,'创建群聊').click()


    def search(self):
        """
        搜索群聊
        :return:
        """
        self.wait_element_is_visible(self.operate_loc, '右上角操作').click()
        self.wait_element_is_visible(self.search_group, '搜索群聊').click()


if __name__ == '__main__':
    from appium import webdriver
    from page_objects.navigation_page import NavigationPage

    desird_caps = {
        "platformName": "Android",
        "deviceName": "5596f2",
        "appPackage": "com.smwl.x7market",
        # "automationName": 'UIAutomator2',
        "appActivity": "com.smwl.x7market.activity.MainActivity",
        # 设置两个指令之间最大超时时间
        "newCommandTimeout": 300,
        "unicodeKeyboard": True,
        # 不清理缓存数据
        'noReset': True
        # 测试前后会卸载相关APP，必现搭配APP参数使用，否则会报错
        # 'fullReset': True,
        # 'app': 'D:../xx.apk'
        }

    driver = webdriver.Remote('http://127.0.0.1:4723/wd/hub', desird_caps)
    np = NavigationPage(driver)
    np.switch_navigation('群聊')
    # page = Impage(driver)
    # page.select_Im_by_name('西游女儿国')
    # page.delay(2)
    # page.send_messages('什么东西')
    # page.delay(2)
    # page.back_messages('什么东西')

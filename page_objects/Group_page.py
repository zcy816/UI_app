# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/18 15:15
# Author:xiaobin
# File:Group_page.py
# Software:PyCharm

from appium.webdriver.common.mobileby import MobileBy
from page_objects.base_page import AppBasePage
from appium.webdriver.common.touch_action import TouchAction


class GroupPage(AppBasePage):
    name = '群聊页面'

    # 群聊输入框
    input_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_editTextMessage_et')

    # 发送按钮
    send_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/yunXin_messageEdit_commit_tv')

    # 撤回按钮
    withdraw_btn_loc = (MobileBy.XPATH, '(//android.view.ViewGroup[@resource-id="com.smwl.x7market:id/root_cl"])[5]')

    # 表情按钮
    emoji_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/yunXin_messageEdit_emoji_iv')

    # emoji通用表情12
    universal_emoji_loc = (MobileBy.XPATH,'//androidx.viewpager.widget.ViewPager[@resource-id="com.smwl.x7market:id/scrPlugin"]/androidx.recyclerview.widget.RecyclerView/android.widget.RelativeLayout[12]')

    # 自定义表情
    customize_emoji = (MobileBy.XPATH,'//android.widget.ImageButton[2]')

    # 添加按钮
    add_btn_loc = (MobileBy.XPATH, '//android.widget.GridView/android.widget.LinearLayout[1]')

    # 添加表情
    add_emoji = (MobileBy.XPATH,'//android.widget.GridView[@resource-id="com.smwl.x7market:id/act_x7FaceManage_gridView"]/android.widget.RelativeLayout[1]')

    # 选择图片
    select_picture = (MobileBy.XPATH, '(//android.widget.FrameLayout[@resource-id="com.smwl.x7market:id/picker_photo_grid_item_select_hotpot"])[1]')

    # 确定按钮
    confirm_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/x7_album_community_send_tv')

    # 整理按钮
    sort_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/toolbar_right_operate_tv')

    # 选择表情
    select_emoji = (MobileBy.XPATH,'(//android.widget.CheckBox[@resource-id="com.smwl.x7market:id/item_x7FaceManage_checkBox"])[1]')

    # 删除按钮
    delete_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/act_x7FaceManage_delete_tv')

    # 返回按钮
    back_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/toolbar_back_iv')

    # 图片
    picture_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/yunXin_messageEdit_addPic_iv')

    # 发送图片
    send_picture_loc = (MobileBy.ID,'com.smwl.x7market:id/x7_album_send_image_number_tv')

    # 列表右上角按钮
    operate_loc = (MobileBy.ID,'com.smwl.x7market:id/act_myGroup_more_operate_iv')

    # 创建群聊
    create_group_loc = (MobileBy.XPATH,'/hierarchy/android.widget.FrameLayout/android.widget.FrameLayout[1]/android.widget.LinearLayout/android.widget.LinearLayout[1]/android.widget.TextView')

    # 搜索群聊
    search_group_loc = (MobileBy.XPATH,'/hierarchy/android.widget.FrameLayout/android.widget.FrameLayout[1]/android.widget.LinearLayout/android.widget.LinearLayout[2]/android.widget.TextView')

    # 群聊更多
    more_btn_loc = (MobileBy.ID,'com.smwl.x7market:id/toolbar_right_iv')

    # 积分礼包
    integral_gift_loc = (MobileBy.XPATH,'//androidx.viewpager.widget.ViewPager[@resource-id="com.smwl.x7market:id/credit_gift_vp"]/android.widget.LinearLayout')

    # 领取
    receive_gift_loc = (MobileBy.ID,'com.smwl.x7market:id/credit_gift_look')


    def select_group_by_name(self, name):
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


    def create_group(self):
        """
        创建群聊
        :return:
        """
        self.wait_element_is_visible(self.operate_loc,'右上角操作').click()
        self.wait_element_is_visible(self.create_group_loc,'创建群聊').click()


    def search_group(self):
        """
        搜索群聊
        :return:
        """
        self.wait_element_is_visible(self.operate_loc, '右上角操作').click()
        self.wait_element_is_visible(self.search_group_loc, '搜索群聊').click()


    def send_messages(self, messages):
        """
        发送群聊消息
        :param messages: 消息内容
        :return:
        """
        try:
            self.wait_element_is_visible(self.input_loc, '群聊输入框').click()
            self.wait_element_is_visible(self.input_loc, '群聊输入框').send_keys(messages)
            self.wait_element_is_visible(self.send_btn_loc, '发送消息').click()
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('定位群聊输入框异常')
            raise e

    def withdraw_messages(self, messages):
        """
        撤回消息
        :param messages: 被撤回的消息内容
        :return:
        toast：撤回成功
        """
        try:
            # 被撤回的消息
            el = driver.find_element(MobileBy.XPATH, ('//android.widget.TextView[@text="{}"]'.format(messages)))
            TouchAction(driver).long_press(el).perform()
            self.delay(1)
            self.wait_element_is_visible(self.withdraw_btn_loc, '撤回按钮').click()
            self.logger.info('消息撤回成功')
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('定位群聊输入框异常')
            raise e


    def send_emoji(self):
        """
        发送通用表情
        :return:
        """
        self.wait_element_is_visible(self.emoji_btn_loc, '表情').click()
        self.wait_element_is_visible(self.universal_emoji_loc, '选择通用表情').click()
        self.wait_element_is_visible(self.send_btn_loc, '发送').click()
        self.delay(2)


    def add_customize_emoji(self):
        """
        添加自定义表情
        :return:
        toast:成功添加1张图片到我的收藏
        """
        self.wait_element_is_visible(self.emoji_btn_loc, '表情').click()
        self.wait_element_is_visible(self.customize_emoji, '自定义表情').click()
        self.wait_element_is_visible(self.add_btn_loc, '添加').click()
        self.wait_element_is_visible(self.add_emoji, '添加表情').click()
        self.wait_element_is_visible(self.select_picture, '选择图片').click()
        self.wait_element_is_visible(self.confirm_btn_loc, '确定').click()


    def delete_customize_emoji(self):
        """
        删除自定义表情
        :return:
        toast:成功删除1个表情
        """
        self.wait_element_is_visible(self.emoji_btn_loc, '表情').click()
        self.wait_element_is_visible(self.customize_emoji, '自定义表情').click()
        self.wait_element_is_visible(self.add_btn_loc, '添加').click()
        self.wait_element_is_visible(self.sort_btn_loc, '整理').click()
        self.wait_element_is_visible(self.select_emoji, '选择表情').click()
        self.wait_element_is_visible(self.delete_btn_loc, '删除').click()


    def send_picture(self):
        """
        发送图片
        :return:
        """
        # self.wait_element_is_visible(self.back_btn_loc, '返回').click()
        self.wait_element_is_visible(self.picture_btn_loc, '图片').click()
        self.wait_element_is_visible(self.select_picture, '选择图片').click()
        self.wait_element_is_visible(self.send_picture_loc, '发送图片').click()



    def enter_group_detail(self):
        """
        进入群聊详情页
        :return:
        """
        self.wait_element_is_visible(self.more_btn_loc, '更多').click()


    def integral_gift(self):
        """
        领取积分礼包
        :return:
        toast1:未满足条件或已过期
        toast2:领取礼包成功！
        """
        if self.wait(MobileBy.XPATH,'//androidx.viewpager.widget.ViewPager[@resource-id="com.smwl.x7market:id/credit_gift_vp"]/android.widget.LinearLayout'):
            self.wait_element_is_visible(self.receive_gift_loc, '领取').click()
        else:
            self.get_page_screenshot()
            self.logger.error('未配置群聊积分礼包')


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
    page = GroupPage(driver)
    page.select_group_by_name('自动化测试群')
    # page.delay(2)
    # page.send_messages('autotest')
    page.delay(2)
    page.send_picture()

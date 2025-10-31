# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/9/13 10:23
# Author:Test-hejunrong
# File:Game_page.py
# Software:PyCharm

from common.base_case import BaseCase
from page_objects.base_page import AppBasePage
from appium.webdriver.common.mobileby import MobileBy
from page_objects.init_account_page import InitAccountPage

class GamePage(AppBasePage, BaseCase):
    name = 'APP首页'

    # 隐私政策同意按钮
    agree_policy_loc = (MobileBy.ID, 'com.smwl.x7market:id/privacy_policy_agree_tv')

    # 弹窗广告关闭按钮
    close_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_dismiss_img')

    # 首页分栏
    home_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("首页")')

    # 新游分栏
    new_game_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("新游")')

    # 预约分栏
    reserve_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("预约")')

    # 排行分栏
    rank_column_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("排行")')

    # 小7月卡icon
    month_card_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/x7_homepage_month_card_vip_iv')

    # 月卡文本
    month_card_text = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("月卡")')

    # 签到按钮
    sign_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/sign_in_transition_iv')

    # 今日推荐游戏
    first_recommend_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("今日推荐")')

    # 今日首发游戏
    first_publish_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("今日首发")')

    # 进入直播间
    enter_live_btn = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("进入直播间")')

    # 直播预告时间
    live_time_icon = (MobileBy.ID, 'com.smwl.x7market:id/live_time_entrance_tip_tv')

    # 搜索游戏框
    search_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/search_content')
    search_game_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/search_bar_search_et')

    # 搜索按钮
    search_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/search_bar_search_tv')

    # 游戏详情页
    details_title_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("详情")')

    # 分享按钮
    share_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_more_right_iv')

    # 顶部社区导航栏
    community_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("社区")')

    # 游戏开服
    game_kaifu_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_kai_fu_tv')

    # 关闭开服按钮
    close_kaifu_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_kaiFuList_close_iv')

    # 全部公告
    all_notice_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_top_notice_all_tv')

    # 第一条公告
    first_notice_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().resourceId("com.smwl.x7market:id/item_gameNotice_jianTou_iv").instance(0)')

    # 返回按钮
    back_btn_loc = (MobileBy.ID, 'com.smwl.x7market:id/myView_title_back_iv')
    back_btn_loc2 = (MobileBy.ID, 'com.smwl.x7market:id/imageview_title_left')

    # 开局号
    init_account_loc = (MobileBy.ID, 'com.smwl.x7market:id/init_account_title_tv')

    # 我知道了
    know_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我知道了")')

    # 放心玩
    free_to_play = (MobileBy.ID, 'com.smwl.x7market:id/free_to_play_title_tv')

    # 免费版标签
    free_tag = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_free_tag_click_tv')

    # 游戏折扣标签
    game_discount = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_discount_click_tv')

    # 天天送xxx
    introduction_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_introduction_tag_question_iv')

    # 代金券
    voucher_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("张代金券")')

    # 使用
    use_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("使用").instance(0)')

    # 游戏充值时自动使用代金券
    voucher_text_loc = (MobileBy.ID, 'com.smwl.x7market:id/explain_tv')

    # 礼包
    gift_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textContains("个礼包")')

    # 领取
    receive_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("领取").instance(0)')

    # 领取成功
    success_text_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("领取成功")')

    # 复制
    copy_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("复制").instance(0)')

    # 关闭礼包弹窗
    close_gift_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_receive_gift_code_close_iv')

    # 进入游戏悬浮球内领取充值礼包哦~
    gift_text_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_gift_remind_content_tv')

    # 加入群聊
    enter_group_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("加入群聊")')

    # 隐私政策
    privacy_policy_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("隐私政策")')

    # 隐私政策内容
    privacy_policy_content_loc = (MobileBy.ID, 'com.smwl.x7market:id/dialog_basics_content_tv')

    # 取消按钮
    cancel_btn_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("取消")')

    # 详情页云试玩按钮
    cloud_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_download_cloud_try_tv')

    # 开始游戏
    start_game_loc = (MobileBy.ID, 'com.smwl.x7market:id/game_detail_bottom_download_layout')

    # 上次登录
    last_login_loc = (MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("上次登录")')

    def agree_popup_policy(self):
        """
        同意隐私政策弹窗
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/privacy_policy_agree_tv'):
            self.logger.info('弹出隐私政策弹窗')
            self.wait_element_is_visible(self.agree_policy_loc, '同意').click()

    def close_popup_ad(self):
        """
        关闭弹窗广告
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_dismiss_img'):
            self.logger.info('弹出弹窗广告')
            self.wait_element_is_visible(self.close_btn_loc, '关闭').click()

    def enter_home_list(self):
        """
        进入首页分栏
        :return:
        """
        self.wait_element_is_visible(self.home_column_loc, '首页').click()

    def enter_new_game_list(self):
        """
        进入新游列表
        :return:
        """
        self.wait_element_is_visible(self.new_game_column_loc, '新游').click()

    def enter_reserve_list(self):
        """
        进入预约列表
        :return:
        """
        self.wait_element_is_visible(self.reserve_column_loc, '预约').click()

    def enter_rank_list(self):
        """
        进入排行榜列表
        :return:
        """
        self.wait_element_is_visible(self.rank_column_loc, '排行榜').click()

    def enter_sign_page(self):
        """
        进入签到页面
        :return:
        """
        self.wait_element_is_visible(self.sign_btn_loc, '签到').click()
        self.delay(3)

    def enter_guide_page(self):
        """
        进入月卡引导页面
        :return:
        """
        self.wait_element_is_visible(self.month_card_btn_loc, '小7月卡icon').click()
        self.delay(2)
        try:
            text = self.wait_element_is_visible(self.month_card_text, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('小7月卡页面异常')
            raise e

    def enter_first_publish_page(self):
        """
        进入今日推荐/首发游戏详情页
        :return:
        """
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("今日推荐")'):
            self.wait_element_is_visible(self.first_recommend_loc, '今日推荐').click()
        elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("今日首发")'):
            self.wait_element_is_visible(self.first_publish_loc, '今日首发').click()
        else:
            self.get_page_screenshot()
            self.logger.error('没有找到今日推荐/首发')
            return self
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_free_tag_title_tv'):
            self.logger.info('免费版标签')
            self.wait_element_is_visible(self.free_tag, '免费版标签').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_discount_title_tv'):
                self.logger.info('游戏折扣标签')
                self.wait_element_is_visible(self.game_discount, '折扣标签').click()
        elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_discount_title_tv'):
            self.logger.info('游戏折扣标签')
            self.wait_element_is_visible(self.game_discount, '折扣标签').click()
        try:
            self.wait_element_is_visible(self.community_loc, '点击社区分栏').click()
            self.delay(0.5)
            self.wait_element_is_visible(self.details_title_loc, '点击详情分栏').click()
            text = self.wait_element_is_visible(self.details_title_loc, '获取控件文本').get_text()
            return text
        except Exception as e:
            self.get_page_screenshot()
            self.logger.error('没有找到对应元素')
            raise e

    def enter_live_page(self):
        """
        进入直播间
        :return:
        """
        try:
            self.enter_first_publish_page()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("直播")'):
                self.logger.info('首发游戏正在直播')
                self.wait_element_is_visible(self.enter_live_btn, '进入直播间').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_bottom_tv', 30):
                    self.logger.info('进入直播间成功')
                else:
                    self.get_page_screenshot()
                    self.logger.error('直播间未找到输入框')
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_time_entrance_tip_tv'):
                self.logger.info('主播离开一下')
                self.wait_element_is_visible(self.live_time_icon, '点击直播预告时间').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/live_bottom_tv', 30):
                    self.logger.info('进入直播间成功')
                else:
                    self.get_page_screenshot()
                    self.logger.error('直播间未找到输入框')
            else:
                self.get_page_screenshot()
                self.logger.error('首发游戏没有进行直播')
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def enter_search_page(self, game_name):
        """
        进入搜索页
        :param game_name:
        :return:
        """
        self.wait_element_is_visible(self.search_game_loc, '搜索游戏框').click()
        self.wait_element_is_visible(self.search_game_loc2, '输入游戏名称').send_keys(game_name)
        self.delay(1)
        self.wait_element_is_visible(self.search_btn_loc, '搜索').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}")', 10):
            search_result = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}")')
            text = self.wait_element_is_visible(search_result, '获取控件文本').get_text()
            return text
        else:
            self.get_page_screenshot()
            self.logger.error('没有搜索出对应游戏')
            return None

    def enter_details_page(self, game_name):
        """
        进入游戏详情页
        :param game_name:
        :return:
        """
        self.wait_element_is_visible(self.search_game_loc, '搜索游戏框').click()
        self.wait_element_is_visible(self.search_game_loc2, '输入游戏名称').send_keys(game_name)
        self.delay(1)
        self.wait_element_is_visible(self.search_btn_loc, '搜索').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}").instance(1)', 10):
            game = (MobileBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{game_name}").instance(1)')
            self.delay(1)
            self.wait_element_is_visible(game, '选择游戏').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_free_tag_title_tv'):
                self.logger.info('免费版标签')
                self.wait_element_is_visible(self.free_tag, '免费版标签').click()
                if self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_discount_title_tv'):
                    self.logger.info('游戏折扣标签')
                    self.wait_element_is_visible(self.game_discount, '折扣标签').click()
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_detail_discount_title_tv'):
                self.logger.info('游戏折扣标签')
                self.wait_element_is_visible(self.game_discount, '折扣标签').click()
            self.wait_element_is_visible(self.community_loc, '点击社区分栏').click()
            self.delay(0.5)
            self.wait_element_is_visible(self.details_title_loc, '点击详情分栏').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("详情")', 5):
                self.logger.info('进入游戏详情页成功')
            else:
                self.get_page_screenshot()
                self.logger.error('没有找到详情页')
        else:
            self.get_page_screenshot()
            self.logger.error('没有搜索出对应游戏')
        self.delay(2)

    def enter_game_share(self):
        """
        进入游戏详情页分享界面
        :return:
        """
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/myView_title_more_right_iv',10):
            self.wait_element_is_visible(self.share_btn_loc, '分享').click()
        else:
            self.get_page_screenshot()
            self.logger.error('没有找到分享按钮')

    def enter_community_page(self):
        """
        进入社区页
        :return:
        """
        self.wait_element_is_visible(self.community_loc, '进入社区').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/community_publish_sl'):
            self.logger.info('进入社区成功')
        else:
            self.get_page_screenshot()
            self.logger.error('没有找到社区发布按钮')

    def enter_cloud_game(self):
        """
        进入云玩
        :return:
        """
        self.wait_element_is_visible(self.cloud_game_loc, '云试玩').click()

    def enter_init_account(self):
        """
        进入开局号列表
        :return:
        """
        self.wait_element_is_visible(self.init_account_loc, '点击开局号').click()
        if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_title_tv'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
            self.click_remind_text()
        max_attempts = 5  # 最大尝试次数
        attempts = 0
        iap = InitAccountPage(self.driver, self.udid)
        while attempts < max_attempts:
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/init_account_empty_list_desc'):
                num = int(iap.get_district())
                iap.select_district(f'极速{num - 1}服')
                attempts += 1
            else:
                break

    def enter_free_to_play(self):
        """
        进入放心玩页面
        :return:
        """
        self.wait_element_is_visible(self.free_to_play, '点击放心玩').click()
        if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("我知道了")'):
            self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()

    def view_game_kaifu(self):
        """
        查看游戏开服
        :return:
        """
        try:
            self.wait_element_is_visible(self.game_kaifu_loc, '游戏开服').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/item_gameDetailKaiFu_left_ll'):
                self.logger.info('开服信息展示正常')
                text = '开服正常'
                self.wait_element_is_visible(self.close_kaifu_loc, '关闭开服').click()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('没有找到开服信息')
                self.wait_element_is_visible(self.close_kaifu_loc, '关闭开服').click()
                return None
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def view_notice(self):
        """
        查看公告
        :return:
        """
        try:
            self.wait_element_is_visible(self.all_notice_loc, '全部公告').click()
            self.wait_element_is_visible(self.first_notice_loc, '第一条公告').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/headerView_gameNoticeDetail_titleName_tv'):
                self.logger.info('公告内容展示正常')
                text = '公告正常'
                self.wait_element_is_visible(self.back_btn_loc, '返回').click()
                self.wait_element_is_visible(self.back_btn_loc2, '返回').click()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('没有找到公告内容')
                self.wait_element_is_visible(self.back_btn_loc, '返回').click()
                self.wait_element_is_visible(self.back_btn_loc2, '返回').click()
                return None
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def view_introduction(self):
        """
        查看游戏介绍:天天送xxx
        :return:
        """
        try:
            self.wait_element_is_visible(self.introduction_loc, '点击天天送xxx').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/daily_coupon_tag_content_tv'):
                self.logger.info('天天送xxx弹窗正常')
                text = '天天送xxx正常'
                self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('天天送xxx弹窗异常')
                self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
                return None
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def view_voucher(self):
        """
        查看代金券
        :return:
        """
        try:
            self.wait_element_is_visible(self.voucher_loc, '代金券').click()
            self.wait_element_is_visible(self.use_btn_loc, '使用').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/explain_tv'):
                self.logger.info('代金券弹窗正常')
                text = self.wait_element_is_visible(self.voucher_text_loc, '代金券文本').get_text()
                self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
                self.wait_element_is_visible(self.back_btn_loc, '返回').click()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('代金券弹窗异常')
                self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
                self.wait_element_is_visible(self.back_btn_loc, '返回').click()
                return None
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def view_gift(self):
        """
        查看领取礼包
        :return:
        """
        try:
            self.wait_element_is_visible(self.gift_loc, '礼包').click()
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("领取")'):
                self.logger.info('存在可领取礼包')
                self.wait_element_is_visible(self.receive_btn_loc, '领取').click()
                text = self.get_toast_msg()
                self.logger.info(f'礼包领取toast信息：{text}')
                self.wait_element_is_visible(self.back_btn_loc, '返回').click()
                return text
            elif self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("复制")'):
                self.logger.info('当前游戏礼包已领取完毕，存在复制按钮')
                self.wait_element_is_visible(self.copy_btn_loc, '复制').click()
                text = self.get_toast_msg()
                self.logger.info(f'礼包复制toast信息：{text}')
                self.wait_element_is_visible(self.back_btn_loc, '返回').click()
                return text
        except Exception:
            if self.wait(MobileBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("领取成功")'):
                self.logger.info('普通礼包领取成功')
                text = self.wait_element_is_visible(self.success_text_loc, '礼包文本').get_text()
                self.wait_element_is_visible(self.close_gift_loc, '关闭领取弹窗').click()
                self.wait_element_is_visible(self.back_btn_loc, '返回').click()
                return text
            elif self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_gift_remind_content_tv'):
                text = self.wait_element_is_visible(self.gift_text_loc, '礼包文本').get_text()
                self.logger.info('充值礼包提示弹窗正常')
                self.wait_element_is_visible(self.know_btn_loc, '我知道了').click()
                self.wait_element_is_visible(self.back_btn_loc, '返回').click()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('礼包领取异常')
                self.wait_element_is_visible(self.back_btn_loc, '返回').click()
                return None

    def view_group(self):
        """
        查看游戏群聊
        :return:
        """
        try:
            self.swipe_by_direction('up', action='向上滑动', duration=1000, distance=500)
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_group_left_avtar_iv') and self.wait(MobileBy.ID, 'com.smwl.x7market:id/game_group_right_avtar_iv'):
                text = self.wait_element_is_visible(self.enter_group_loc, '加入群聊').get_text()
                self.logger.info('游戏群聊展示正常')
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('群聊消息展示异常')
                return None
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def view_privacy_policy(self):
        """
        查看隐私政策
        :return:
        """
        try:
            self.swipe_by_direction('up', action='向上滑动', duration=1000, distance=500)
            self.wait_element_is_visible(self.privacy_policy_loc, '隐私政策').click()
            if self.wait(MobileBy.ID, 'com.smwl.x7market:id/dialog_basics_content_tv'):
                text = self.wait_element_is_visible(self.privacy_policy_content_loc, '隐私政策内容').get_text()
                self.logger.info('隐私政策展示正常')
                self.wait_element_is_visible(self.cancel_btn_loc, '取消').click()
                return text
            else:
                self.get_page_screenshot()
                self.logger.error('隐私政策跳转异常')
                return None
        except Exception as e:
            self.get_page_screenshot()
            raise e

    def h5_game_interception(self):
        """
        h5游戏拦截
        :return:
        """
        self.wait_element_is_visible(self.start_game_loc, '开始游戏').click()
        self.wait_element_is_visible(self.last_login_loc, '上次登录').click()
        try:
            toast = self.get_toast_msg()
            return toast
        except Exception as e:
            self.get_page_screenshot()
            raise e

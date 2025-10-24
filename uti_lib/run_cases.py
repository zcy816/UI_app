# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: run_cases.py
# @Author: Test-hejunrong
# @Time: 2024/5/28 11:13

import os
import re
import shutil
import time
import json
import requests
import subprocess
import uvicorn
from pydantic import BaseModel
from uti_lib.apk_handler import ApkHandler
from fastapi import FastAPI, BackgroundTasks, HTTPException
from typing import Optional, Dict, List, Any

auto = FastAPI()

class TestResult:
    def __init__(self, json_files: Optional[Dict[str, Any]] = None):
        self.json_files = json_files

    @staticmethod
    def get_markers():
        """
        获取pytest.ini文件中的标记
        :return:
        """
        marker_pattern = re.compile(r'^\s*(\w+):', re.MULTILINE)
        markers = []
        try:
            with open('../pytest.ini', 'r', encoding='utf-8') as file:
                content = file.read()
                markers = marker_pattern.findall(content)
        except FileNotFoundError:
            print("pytest.ini file not found.")
        except Exception as e:
            print(f"An error occurred: {e}")
        return markers

    @staticmethod
    def execute_pytest(name: str, report_name: str, mark_name: list):
        """
        执行pytest测试
        :param name: 测试用例名称
        :param report_name: 测试报告名称
        :param mark_name: 测试用例标记名称列表
        :return:
        """
        print(f"mark_name: {mark_name}")
        if mark_name == ["all"]:
            command = f'pytest -vs --durations=0 --alluredir ./result/allure/{name}/{report_name}'
            print(f"执行命令: {command}")
        elif mark_name:
            marks = " or ".join(mark_name)
            command = f'pytest -m "{marks}" -vs --durations=0 --alluredir ./result/allure/{name}/{report_name}'
            print(f"执行命令: {command}")
        else:
            command = ''
            print("请输入正确的测试用例标记名称")
        try:
            subprocess.check_output(command, shell=True)
        except subprocess.CalledProcessError as e:
            print(f"执行命令失败: {e}")
            raise e

    @staticmethod
    def get_test_report(name: str, report_name: str):
        """
        生成测试报告
        :param name: 测试用例名称
        :param report_name: 测试报告名称
        :return:
        """
        command = f'allure generate ./result/allure/{name}/{report_name} -o ./result/report/{name}/{report_name}'
        try:
            subprocess.check_output(command, shell=True)
        except subprocess.CalledProcessError as e:
            print(f"执行命令失败: {e}")
            raise e

    @staticmethod
    def read_json_files(name: str, report_name: str):
        """
        读取测试报告json文件
        :param name: 测试用例名称
        :param report_name: 测试报告名称
        :return:
        """
        json_files = [file for file in os.listdir(f'./result/allure/{name}/{report_name}/') if file.endswith('-result.json')]
        json_contents = []
        for json_file in json_files:
            with open(f'./result/allure/{name}/{report_name}/{json_file}', 'r', encoding='utf-8') as f:
                json_content = json.load(f)
                module = next((label['value'] for label in json_content['labels'] if label['name'] == 'feature'), 'Unknown')
                if module == json_content['name']:
                    new_name = json_content['name']
                else:
                    new_name = f"{module}_{json_content['name']}"
                json_contents.append({'name': new_name, 'status': json_content['status']})
        return json_contents

    @staticmethod
    def delete_old_report_data(name: str, report_name: str):
        """
        删除除了新生成的报告之外的全部报告
        :param name: 测试用例名称
        :param report_name: 新生成的测试报告名称
        :return:
        """
        allure_path = os.path.join("../result/allure/", name)
        report_path = os.path.join("../result/report/", name)

        def delete_old_files(path, exclude):
            if os.path.exists(path):
                for root, dirs, files in os.walk(path):
                    for dir_name in dirs:
                        dir_path = os.path.join(root, dir_name)
                        if dir_name != exclude:
                            shutil.rmtree(dir_path)
                            print(f"删除旧目录: {dir_path}")
                    for file_name in files:
                        file_path = os.path.join(root, file_name)
                        if file_name != exclude:
                            os.remove(file_path)
                            print(f"删除旧文件: {file_path}")
        try:
            delete_old_files(allure_path, report_name)
            delete_old_files(report_path, report_name)
        except PermissionError:
            print(f"没有权限删除报告目录 '{allure_path}' or '{report_path}'")
        except Exception as e:
            print(f"删除目录时发生错误: {e}")


def execute_cases(mark_name):
    """
    执行用例
    :param mark_name: 测试用例标记名称
    :return:
    """
    start_time = int(time.time())
    # 测试报告路径
    name = time.strftime('%Y-%m-%d')
    report_name = time.strftime('%H-%M-%S')
    # 执行pytest测试
    tr = TestResult()
    tr.execute_pytest(name, report_name, mark_name)
    # 生成测试报告
    tr.get_test_report(name, report_name)
    json_contents = tr.read_json_files(name, report_name)
    end_time = int(time.time())

    # 请求服务端接口返回结果
    data = {
        "startTime": start_time,
        "endTime": end_time,
        "results": json_contents,
        "errorCode": '1',
        "errorMsg": None
    }
    try:
        response = requests.post("https://pub-dev.msshuo.cn/manage_game/automatedTest/addTestReport", json=data)
        response.raise_for_status()
        print(data)
        print(type(data))
        print(response)
        print("通知服务端成功")
        # response_data = response.json()
        # print(f"通知服务端成功：{response_data}")
    except requests.exceptions.RequestException as e:
        print(f"通知服务端失败: {e}")
        raise e

    # 删除测试报告数据
    tr.delete_old_report_data(name, report_name)


class ExecuteRequest(BaseModel):
    url: str
    mark_name: List[str]


@auto.post("/execute/")
async def run_cases(request: ExecuteRequest, background_tasks: BackgroundTasks = BackgroundTasks()):
    """
    异步处理
    :param background_tasks: 后台任务
    :param request: 请求参数
    :return:
    """
    start_time = int(time.time())
    url = request.url
    mark_name = request.mark_name
    ah = ApkHandler()

    # 检查设备上是否存在对应的包名
    error_msg = None
    if not ah.check_package_installed():
        error_msg = "APP未安装"
        end_time = int(time.time())
        # 请求服务端接口返回结果
        data = {
            "startTime": start_time,
            "endTime": end_time,
            "results": None,
            "errorCode": '-1',
            "errorMsg": error_msg
        }
        try:
            response = requests.post("https://pub-dev.msshuo.cn/manage_game/automatedTest/addTestReport", json=data)
            response.raise_for_status()
            print(data)
            print(type(data))
            print(response)
            print("通知服务端成功")
            # response_data = response.json()
            # print(f"通知服务端成功：{response_data}")
        except requests.exceptions.RequestException as e:
            print(f"通知服务端失败: {e}")
            raise e
        return HTTPException(status_code=400, detail=error_msg)

    # APP前置处理：卸载、下载、安装、删除
    ah.uninstall_app()
    ah.download_app(url)
    ah.install_app()
    ah.delete_app()

    # 获取有效标记值
    valid_marks = TestResult.get_markers()
    valid_marks.append("all")

    # 过滤空字符串、重复项，并去除前后空格
    if mark_name:
        mark_name = list(set([mark.strip() for mark in mark_name if mark.strip()]))

    # 作为后台任务返回执行状态
    background_tasks.add_task(execute_cases, mark_name)
    return HTTPException(status_code=200, detail="测试用例执行中")


if __name__ == '__main__':
    uvicorn.run(auto, host="127.0.0.1", port=8000)

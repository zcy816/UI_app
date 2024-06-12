# !/usr/bin/env python3.8
# -*- coding: utf-8 -*-
# @Software: PyCharm
# @File: run_cases.py
# @Author: Test-hejunrong
# @Time: 2024/5/28 11:13

import os
import time
import json
import subprocess
import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional

app = FastAPI()


class TestResult(BaseModel):
    status: str
    message: str
    json_files: Optional[list] = None
    error: str = None


def run_command(command: str, error_message: str):
    try:
        subprocess.check_output(command, shell=True)
    except subprocess.CalledProcessError as e:
        return TestResult(status="error", message=error_message, error=str(e))
    return None


def get_allure_json(name: str, report_name: str, mark_name: str = None):
    if mark_name and mark_name.strip():
        command = f'pytest -m {mark_name} --alluredir ./result/allure/{name}/{report_name}'
    else:
        command = f'pytest --alluredir ./result/allure/{name}/{report_name}'
    return run_command(command, "测试执行失败")


def get_test_report(name: str, report_name: str):
    command = f'allure generate ./result/allure/{name}/{report_name} -o ./result/report/{name}/{report_name}'
    return run_command(command, "测试报告生成失败")


def read_json_files(name: str, report_name: str):
    json_files = [file for file in os.listdir(f'./result/allure/{name}/{report_name}/') if file.endswith('-result.json')]
    json_contents = []
    for json_file in json_files:
        with open(f'./result/allure/{name}/{report_name}/{json_file}', 'r', encoding='utf-8') as f:
            json_content = json.load(f)
            json_contents.append({'name': json_content['name'], 'status': json_content['status']})
    return json_contents


@app.get("/test/", tags=["APP自动化测试"], summary="测试用例接口", description="根据输入的mark_name夹具执行用例，输入为空时，默认执行所有的用例。以下是mark_name的取值：\none(一键登录)、out(退出登录)、user(账号密码登录)、code(验证码登录)、down(下载安装)、IM(群聊)、msg(消息)、home(主页)、init(开局后)、live(直播)、sign(签到)、vou(代金券)、post(玩家圈子)、mon(月卡)、cloud(云玩)、play(快玩双开)、success(正向用例)、fail(反向用例)")
def auto_test(mark_name: str = None):
    name = time.strftime('%Y%m%d')
    report_name = time.strftime('%H%M%S')

    result = get_allure_json(name, report_name, mark_name)
    report_result = get_test_report(name, report_name)
    json_contents = read_json_files(name, report_name)

    if result and result.status == "error":
        return TestResult(status="error", message=result.message, error=result.error, json_files=json_contents if json_contents else None)
    elif report_result and report_result.status == "error":
        return TestResult(status="error", message=report_result.message, error=report_result.error, json_files=json_contents if json_contents else None)
    else:
        return TestResult(status="success", message="测试完成", json_files=json_contents if json_contents else None)


if __name__ == '__main__':
    uvicorn.run(app, host="127.0.0.1", port=8000)

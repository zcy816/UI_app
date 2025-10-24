# !/usr/bin/env python3.8
# encoding: utf-8
# @Software: PyCharm
# @File: apk_handler.py
# @Author: Test-hejunrong
# @Time: 2024/5/3 10:49

import re
import os
import requests
import uvicorn
import subprocess
import settings
from tqdm import tqdm
from pydantic import BaseModel
from page_objects.base_page import AppBasePage
from fastapi import FastAPI, BackgroundTasks

# 从配置文件中获取路径
apk_dir = settings.APK_DIR

auto = FastAPI()

class ApkHandler:
    def __init__(self):
        self.apk_dir = apk_dir
        self.apk_name = None
        self.session = requests.Session()

    @staticmethod
    def uninstall_app():
        """
        卸载已安装的APP
        :return:
        """
        device_id = AppBasePage.get_device_id()
        package_name = settings.DESIRED_CAPS.get("appium:appPackage")
        command = f"adb -s {device_id} uninstall {package_name}"
        print(f"\n===============APP卸载中：===============")
        try:
            subprocess.check_output(command, stderr=subprocess.STDOUT).decode("utf-8", errors='ignore')
            print("APP卸载成功")
            return {"uninstall_result": "success"}
        except subprocess.CalledProcessError as e:
            error_output = e.output.decode("utf-8", errors='ignore')
            print(f"APP卸载失败，错误信息：{error_output}")
            return {"uninstall_result": "failed"}
        except Exception as e:
            print(f"APP卸载失败，错误信息：{str(e)}")
            return {"uninstall_result": "failed"}

    def download_app(self, url):
        """
        下载APP
        :param url: APP下载链接
        :return:
        """
        try:
            response = self.session.get(url, stream=True)
            response.raise_for_status()
            print("\n===============APP下载中：===============")
            print(f"APP下载链接: {url}")
            # 获取总文件大小
            total_size = int(response.headers.get('content-length', 0))
            self.apk_name = url.split('/')[-1]
            # 开始下载
            with tqdm(total=total_size, unit='B', unit_scale=True, desc=self.apk_name) as t:
                with open(os.path.join(self.apk_dir, self.apk_name), 'wb') as f:
                    for chunk in response.iter_content(chunk_size=1024):
                        if chunk:
                            f.write(chunk)
                            t.update(len(chunk))
            print("APP下载成功")
            return {"download_result": "success"}
        except requests.exceptions.HTTPError as http_err:
            print(f"APP下载失败, HTTP错误: {http_err}")
            return {"download_result": "failed"}
        except Exception as err:
            print(f"APP下载过程中发生错误: {err}")
            return {"download_result": "failed"}

    def install_app(self):
        """
        安装APP
        :return:
        """
        package_path = os.path.join(self.apk_dir, self.apk_name)
        command = f"adb -s {AppBasePage.get_device_id()} install -r {package_path}"
        print(f"\n===============APP安装中：===============")
        try:
            subprocess.check_output(command, stderr=subprocess.STDOUT).decode("utf-8", errors='ignore')
            print("APP安装成功")
            return {"install_result": "success"}
        except subprocess.CalledProcessError as e:
            error_output = e.output.decode("utf-8", errors='ignore')
            print(f"APP安装失败，错误信息：{error_output}")
            return {"install_result": "failed"}
        except Exception as e:
            print(f"APP安装失败，错误信息：{str(e)}")
            return {"install_result": "failed"}

    def delete_app(self):
        """
        删除APP文件
        :return:
        """
        try:
            # 删除指定APP文件
            package_path = os.path.join(self.apk_dir, self.apk_name)
            if os.path.exists(package_path):
                os.remove(package_path)
                print(f"\nAPP安装包删除成功")
                return {"delete_result": "success"}
            return None
        except PermissionError:
            print(f"\n无法删除文件或目录，权限不足")
            return None
        except OSError as e:
            print(f"\n在删除文件或目录时遇到错误: {e.strerror}")
            return None
        except Exception as e:
            print(f"\n发生未知错误: {e}")
            return None

    @staticmethod
    def check_package_installed():
        """
        检查设备上是否安装了指定的包名
        :return: 是否安装
        """
        device_id = AppBasePage.get_device_id()
        package_name = settings.DESIRED_CAPS.get("appium:appPackage")
        command = f"adb -s {device_id} shell pm list packages {package_name}"
        try:
            result = subprocess.run(command, capture_output=True, text=True, shell=True, check=True)
            return package_name in result.stdout
        except subprocess.CalledProcessError as e:
            print(f"检查包名时发生错误: {e.stderr}")
            return False
        except Exception as e:
            print(f"发生未知错误: {str(e)}")
            return False


def run(url: str):
    """
    apk处理
    :param url: APP下载链接
    :return:
    """
    ah = ApkHandler()
    # 下载APP
    download_result = ah.download_app(url)
    # 安装APP
    install_result = ah.install_app()
    # 删除APP文件
    delete_result = ah.delete_app()

    # # 请求服务端接口返回结果
    # try:
    #     response = requests.post("http://server_endpoint/api/notify", json={
    #         "download_result": download_result,
    #         "install_result": install_result,
    #         "delete_result": delete_result,
    #         "status": "completed"
    #     })
    #     response.raise_for_status()
    #     print(f"通知服务端成功: {response.json()}")
    #     return {"code": 0, "msg": "数据处理完成"}
    # except requests.exceptions.RequestException as e:
    #     print(f"通知服务端失败: {e}")
    #     raise RuntimeError(f"通知服务端失败: {e}")


class FrontRequest(BaseModel):
    url: str


@auto.post("/front/")
async def data_handler(request: FrontRequest, background_tasks: BackgroundTasks = BackgroundTasks()):
    """
    异步处理
    :param background_tasks: 后台任务
    :param request: 请求参数
    :return:
    """
    # 去除请求参数中的多余空格
    url = request.url
    url = url.strip()if url else url

    # 参数校验
    if not url or url == '':
        return {"code": 1, "msg": "请求参数缺失"}
    elif not re.match(r'^https?://', url) or not url.endswith('.apk'):
        return {"code": 2, "msg": "url格式错误"}

    # 作为后台任务返回执行状态
    background_tasks.add_task(run, url)

    # 请求服务端接口进行通知
    try:
        response = requests.post("http://server_endpoint/api/notify", json={
            "url": url,
            "status": "started"
        })
        response.raise_for_status()
        print(f"通知服务端成功: {response.json()}")
        return {"code": 0, "msg": "数据处理执行中"}
    except requests.exceptions.RequestException as e:
        print(f"通知服务端失败: {e}")
        return {"code": -1, "msg": "通知服务端失败"}


if __name__ == "__main__":
    uvicorn.run(auto, host="127.0.0.1", port=8000)

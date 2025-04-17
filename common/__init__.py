# !/usr/bin/env python3.8
# encoding: utf-8
# Time:2023/8/6 17:28
# Author:Test-hejunrong
# File:__init__.py
# Software:PyCharm

import sys
import os
# 将项目根目录添加到 sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import settings
from .log_handler import get_logger

logger = get_logger(**settings.LOG_CONFIG)

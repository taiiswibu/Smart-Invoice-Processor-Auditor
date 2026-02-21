import os
import sys

# 1. Ép biến môi trường để bỏ qua các bước kiểm tra gây chậm/lỗi
os.environ["PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK"] = "True"
os.environ["FLAGS_enable_pir_api"] = "0"
os.environ["FLAGS_use_mkldnn"] = "0"

import paddle
if not hasattr(paddle.base.libpaddle.AnalysisConfig, 'set_optimization_level'):
    def dummy_func(self, level): pass
    paddle.base.libpaddle.AnalysisConfig.set_optimization_level = dummy_func

from src.ui import render_ui

if __name__ == "__main__":
    render_ui()
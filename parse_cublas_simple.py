#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简化版cuBLAS结果解析工具

# 方法1: 从文件读取
python3 parse_cublas_simple.py cublas_bench.log

# 方法2: 使用管道（实时解析）
bash cublas_bench.sh 2>&1 | tee cublas_bench.log | python3 parse_cublas_simple.py

# 方法3: 从标准输入读取
cat cublas_bench.log | python3 parse_cublas_simple.py

"""

import re
import sys


def parse_and_display(content):
    """解析内容并展示"""
    # 提取Gflops值
    pattern = r'(FP4|FP8|INT8|FP16|BF16|TF32|FP32)\s+.*?Gflops\s*=\s*([0-9.]+)'
    matches = re.findall(pattern, content, re.DOTALL)

    if not matches:
        print("未找到性能数据")
        return

    print("\n" + "=" * 50)
    print(f"{'精度':<10} {'性能(Gflops)':<15} {'性能(TFOPs)'}")
    print("-" * 50)

    for precision, gflops in matches:
        gflops_val = float(gflops)
        tflops_val = gflops_val / 1000
        print(f"{precision:<10} {gflops_val:<15.2f} {tflops_val:.2f}")

    print("=" * 50 + "\n")


if __name__ == '__main__':
    if len(sys.argv) > 1:
        # 从文件读取
        with open(sys.argv[1], 'r') as f:
            content = f.read()
    else:
        # 从标准输入读取
        content = sys.stdin.read()

    parse_and_display(content)
    sys.exit(0)
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CSV Processor CLI - 一个简单的CSV文件命令行处理工具
支持查看、过滤、排序和统计功能
"""

import csv
import sys
import argparse
from collections import defaultdict


def read_csv(filepath):
    """读取CSV文件，返回表头和数据行"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            headers = next(reader)
            rows = [row for row in reader]
        return headers, rows
    except FileNotFoundError:
        print(f"错误: 文件 '{filepath}' 不存在")
        sys.exit(1)
    except Exception as e:
        print(f"错误: 读取文件失败 - {e}")
        sys.exit(1)


def cmd_info(args):
    """查看CSV文件的基本信息"""
    headers, rows = read_csv(args.file)
    print(f"文件: {args.file}")
    print(f"行数: {len(rows)}")
    print(f"列数: {len(headers)}")
    print(f"列名: {', '.join(headers)}")
    print("\n前5行数据:")
    for i, row in enumerate(rows[:5]):
        print(f"  {i}: {row}")


def cmd_filter(args):
    """按条件过滤数据"""
    headers, rows = read_csv(args.file)
    col_idx = headers.index(args.column)
    
    filtered = []
    for row in rows:
        val = row[col_idx]
        try:
            num_val = float(val)
            num_cmp = True
        except ValueError:
            num_val = val
            num_cmp = False
        
        try:
            cmp_value = float(args.value) if num_cmp else args.value
        except ValueError:
            cmp_value = args.value
        
        if args.op == 'gt':
            if num_cmp and num_val > cmp_value:
                filtered.append(row)
            elif not num_cmp and val > args.value:
                filtered.append(row)
        elif args.op == 'lt':
            if num_cmp and num_val < cmp_value:
                filtered.append(row)
            elif not num_cmp and val < args.value:
                filtered.append(row)
        elif args.op == 'eq':
            if num_cmp and num_val == cmp_value:
                filtered.append(row)
            elif not num_cmp and val == args.value:
                filtered.append(row)
        elif args.op == 'gte':
            if num_cmp and num_val >= cmp_value:
                filtered.append(row)
            elif not num_cmp and val >= args.value:
                filtered.append(row)
        elif args.op == 'lte':
            if num_cmp and num_val <= cmp_value:
                filtered.append(row)
            elif not num_cmp and val <= args.value:
                filtered.append(row)
    
    print(f"过滤条件: {args.column} {args.op} {args.value}")
    print(f"匹配行数: {len(filtered)}")
    print(','.join(headers))
    for row in filtered:
        print(','.join(row))


def cmd_sort(args):
    """按指定列排序"""
    headers, rows = read_csv(args.file)
    col_idx = headers.index(args.column)
    
    def sort_key(r):
        val = r[col_idx]
        try:
            return (0, float(val))
        except ValueError:
            return (1, val)
    
    reverse = args.order == 'desc'
    sorted_rows = sorted(rows, key=sort_key, reverse=reverse)
    
    print(f"按 {args.column} {args.order} 排序:")
    print(','.join(headers))
    for row in sorted_rows:
        print(','.join(row))


def cmd_stats(args):
    """对数值列进行统计分析"""
    headers, rows = read_csv(args.file)
    col_idx = headers.index(args.column)
    
    values = []
    for row in rows:
        try:
            values.append(float(row[col_idx]))
        except ValueError:
            continue
    
    if not values:
        print(f"列 '{args.column}' 没有有效的数值数据")
        return
    
    values.sort()
    n = len(values)
    mid = n // 2
    if n % 2 == 0:
        median = (values[mid - 1] + values[mid]) / 2
    else:
        median = values[mid]
    
    total = sum(values)
    mean = total / n
    
    variance = sum((v - mean) ** 2 for v in values) / n
    std_dev = variance ** 0.5
    
    print(f"列: {args.column}")
    print(f"有效数据量: {n}")
    print(f"总和: {total:.2f}")
    print(f"均值: {mean:.2f}")
    print(f"中位数: {median:.2f}")
    print(f"最大值: {max(values):.2f}")
    print(f"最小值: {min(values):.2f}")
    print(f"标准差: {std_dev:.2f}")


def cmd_search(args):
    """按关键字搜索"""
    headers, rows = read_csv(args.file)
    
    results = []
    for row in rows:
        for cell in row:
            if args.keyword in cell:
                results.append(row)
                break
    
    print(f"搜索关键字: {args.keyword}")
    print(f"匹配行数: {len(results)}")
    print(','.join(headers))
    for row in results:
        print(','.join(row))


def main():
    parser = argparse.ArgumentParser(description='CSV文件命令行处理工具')
    subparsers = parser.add_subparsers(dest='command', help='可用命令')
    
    # info 命令
    p_info = subparsers.add_parser('info', help='查看CSV基本信息')
    p_info.add_argument('file', help='CSV文件路径')
    
    # filter 命令
    p_filter = subparsers.add_parser('filter', help='按条件过滤')
    p_filter.add_argument('file', help='CSV文件路径')
    p_filter.add_argument('--column', required=True, help='过滤列名')
    p_filter.add_argument('--op', required=True, choices=['gt', 'lt', 'eq', 'gte', 'lte'], help='比较操作')
    p_filter.add_argument('--value', required=True, help='比较值')
    
    # sort 命令
    p_sort = subparsers.add_parser('sort', help='按列排序')
    p_sort.add_argument('file', help='CSV文件路径')
    p_sort.add_argument('--column', required=True, help='排序列名')
    p_sort.add_argument('--order', default='asc', choices=['asc', 'desc'], help='排序方向')
    
    # stats 命令
    p_stats = subparsers.add_parser('stats', help='统计分析')
    p_stats.add_argument('file', help='CSV文件路径')
    p_stats.add_argument('--column', required=True, help='统计列名')
    
    # search 命令
    p_search = subparsers.add_parser('search', help='关键字搜索')
    p_search.add_argument('file', help='CSV文件路径')
    p_search.add_argument('--keyword', required=True, help='搜索关键字')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    if args.command == 'info':
        cmd_info(args)
    elif args.command == 'filter':
        cmd_filter(args)
    elif args.command == 'sort':
        cmd_sort(args)
    elif args.command == 'stats':
        cmd_stats(args)
    elif args.command == 'search':
        cmd_search(args)


if __name__ == '__main__':
    main()

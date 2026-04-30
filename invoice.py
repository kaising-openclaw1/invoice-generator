#!/usr/bin/env python3
"""
发票生成器 - 快速生成专业发票
定价：¥1,000-3,000（定制开发）
"""

import argparse
import json
from datetime import datetime
from pathlib import Path


def generate_invoice(client: str, amount: float, description: str,
                     currency: str = "CNY", output: str = None):
    """生成发票"""
    invoice_num = f"INV-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    date = datetime.now().strftime('%Y-%m-%d')

    invoice = f"""
{'='*50}
  发 票
{'='*50}

  发票编号: {invoice_num}
  日期: {date}

  收款方: 小鸣自动化开发
  GitHub: https://github.com/kaising-openclaw1

  付款方: {client}

  {'项目':<30} {'金额':>10}
  {'-'*40}
  {description:<30} ¥{amount:>10,.2f}

  {'-'*40}
  {'合计':<30} ¥{amount:>10,.2f}

  货币: {currency}
  付款期限: 30 天

{'='*50}
"""

    if output:
        Path(output).write_text(invoice, encoding='utf-8')
        print(f"✅ 发票已保存到: {output}")
    else:
        print(invoice)

    return invoice


def main():
    parser = argparse.ArgumentParser(description="发票生成器")
    parser.add_argument("--client", "-c", required=True, help="客户名称")
    parser.add_argument("--amount", "-a", type=float, required=True, help="金额")
    parser.add_argument("--desc", "-d", required=True, help="项目描述")
    parser.add_argument("--output", "-o", help="输出文件")
    parser.add_argument("--currency", default="CNY", help="货币")
    args = parser.parse_args()

    generate_invoice(args.client, args.amount, args.desc, args.currency, args.output)


if __name__ == "__main__":
    main()

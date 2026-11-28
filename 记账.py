import json
import os
from datetime import datetime

DATA_FILE = "data.json"

class AccountBook:
    def __init__(self):
        self.records = []
        self.load_data()

    def load_data(self):
        """从 JSON 文件加载数据"""
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, 'r', encoding='utf-8') as f:
                    self.records = json.load(f)
            except:
                self.records = []
        else:
            self.records = []

    def save_data(self):
        """保存数据到 JSON 文件"""
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.records, f, ensure_ascii=False, indent=2)

    def add_record(self):
        """添加一条记录"""
        print("\n--- 添加记录 ---")
        # 类型
        while True:
            rtype = input("类型 (1-收入, 2-支出): ").strip()
            if rtype in ('1', '2'):
                rtype = '收入' if rtype == '1' else '支出'
                break
            print("输入无效，请输入 1 或 2")

        # 金额
        while True:
            amount_str = input("金额: ").strip()
            try:
                amount = float(amount_str)
                if amount <= 0:
                    print("金额必须大于0")
                else:
                    break
            except ValueError:
                print("请输入有效的数字")

        # 分类
        category = input("分类 (例如: 餐饮、购物、工资等): ").strip()
        if not category:
            category = "未分类"

        # 日期 (默认当天)
        date_str = input("日期 (格式 YYYY-MM-DD，直接回车默认为今天): ").strip()
        if date_str:
            try:
                # 验证日期格式
                datetime.strptime(date_str, "%Y-%m-%d")
                date = date_str
            except ValueError:
                print("日期格式错误，将使用今天日期")
                date = datetime.now().strftime("%Y-%m-%d")
        else:
            date = datetime.now().strftime("%Y-%m-%d")

        # 备注
        note = input("备注 (可选): ").strip()

        # 生成 ID (简单使用时间戳 + 序号)
        record_id = len(self.records) + 1
        if self.records:
            record_id = max(r['id'] for r in self.records) + 1

        record = {
            'id': record_id,
            'type': rtype,
            'amount': amount,
            'category': category,
            'date': date,
            'note': note
        }
        self.records.append(record)
        self.save_data()
        print("记录添加成功！")

    def view_records(self, records=None):
        """显示记录列表，可传入过滤后的记录"""
        if records is None:
            records = self.records
        if not records:
            print("暂无记录。")
            return
        print("\n--- 记录列表 ---")
        # 表头
        print(f"{'ID':<4} {'类型':<4} {'金额':<8} {'分类':<10} {'日期':<12} {'备注'}")
        print("-" * 60)
        for r in records:
            print(f"{r['id']:<4} {r['type']:<4} {r['amount']:<8.2f} {r['category']:<10} {r['date']:<12} {r['note']}")

    def statistics(self):
        """统计总收入和总支出"""
        total_income = sum(r['amount'] for r in self.records if r['type'] == '收入')
        total_expense = sum(r['amount'] for r in self.records if r['type'] == '支出')
        balance = total_income - total_expense
        print("\n--- 统计 ---")
        print(f"总收入: {total_income:.2f}")
        print(f"总支出: {total_expense:.2f}")
        print(f"结余: {balance:.2f}")

    def category_stats(self):
        """按分类统计"""
        if not self.records:
            print("暂无记录。")
            return
        categories = {}
        for r in self.records:
            cat = r['category']
            if cat not in categories:
                categories[cat] = {'收入': 0, '支出': 0}
            categories[cat][r['type']] += r['amount']
        print("\n--- 分类统计 ---")
        for cat, amounts in categories.items():
            print(f"{cat}: 收入 {amounts['收入']:.2f}, 支出 {amounts['支出']:.2f}")

    def filter_by_date(self):
        """按日期范围筛选"""
        start = input("起始日期 (YYYY-MM-DD): ").strip()
        end = input("结束日期 (YYYY-MM-DD): ").strip()
        try:
            start_date = datetime.strptime(start, "%Y-%m-%d")
            end_date = datetime.strptime(end, "%Y-%m-%d")
            if start_date > end_date:
                print("起始日期不能大于结束日期")
                return
        except ValueError:
            print("日期格式错误")
            return
        filtered = []
        for r in self.records:
            r_date = datetime.strptime(r['date'], "%Y-%m-%d")
            if start_date <= r_date <= end_date:
                filtered.append(r)
        if filtered:
            self.view_records(filtered)
        else:
            print("该日期范围内没有记录。")

    def delete_record(self):
        """删除一条记录"""
        self.view_records()
        if not self.records:
            return
        try:
            rid = int(input("请输入要删除的记录ID: "))
        except ValueError:
            print("ID必须是数字")
            return
        for i, r in enumerate(self.records):
            if r['id'] == rid:
                confirm = input(f"确定删除记录 ID {rid}? (y/n): ").lower()
                if confirm == 'y':
                    del self.records[i]
                    self.save_data()
                    print("记录已删除")
                else:
                    print("取消删除")
                return
        print(f"未找到ID为 {rid} 的记录")

    def run(self):
        """主菜单循环"""
        while True:
            print("\n" + "=" * 30)
            print("       记账本")
            print("=" * 30)
            print("1. 添加记录")
            print("2. 查看所有记录")
            print("3. 统计总收支")
            print("4. 分类统计")
            print("5. 按日期筛选")
            print("6. 删除记录")
            print("0. 退出")
            choice = input("请选择操作 (0-6): ").strip()
            if choice == '1':
                self.add_record()
            elif choice == '2':
                self.view_records()
            elif choice == '3':
                self.statistics()
            elif choice == '4':
                self.category_stats()
            elif choice == '5':
                self.filter_by_date()
            elif choice == '6':
                self.delete_record()
            elif choice == '0':
                print("感谢使用，再见！")
                break
            else:
                print("无效选择，请重新输入")

if __name__ == "__main__":
    app = AccountBook()
    app.run()
from abc import ABC, abstractmethod


class Computer:
    warranty_days = 30

    def __init__(self, brand, cpu, ram):
        self.brand = brand
        self.cpu = cpu
        self.ram = ram


    def show_info(self):
        print("品牌:", self.brand)
        print("CPU:", self.cpu)
        print("RAM:", self.ram)
        print("保固天數:", self.warranty_days)

    def upgrade_ram(self, new_ram):
        if not new_ram:
            print("記憶體不能為空")
            return

        self.ram = new_ram


# 2. Laptop：繼承 Computer

class Laptop(Computer):

    def __init__(self, brand, cpu, ram, battery):
        super().__init__(brand, cpu, ram)
        self.battery = battery

    def show_info(self):
        super().show_info()
        print("電池容量:", self.battery)


# 3. CustomerRecord：顧客資料模型


class CustomerRecord:

    def __init__(self, customerid, name, phone,
                 computermodel, problem, created_at):

        self.__customerid = customerid
        self.name = name
        self.phone = phone
        self.computermodel = computermodel
        self.problem = problem
        self.created_at = created_at

    def show_self(self):
        print("----------------------")
        print("顧客編號:", self.customerid)
        print("顧客姓名:", self.name)
        print("電話:", self.phone)
        print("電腦型號:", self.computermodel)
        print("故障問題:", self.problem)
        print("建立時間:", self.created_at)

    # 顧客編號：唯讀屬性
    @property
    def customerid(self):
        return self.__customerid

    # 姓名
    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, new_name):
        if new_name is None or new_name.strip() == "":
            raise ValueError("姓名不能為空")

        self.__name = new_name.strip()

    # 電話
    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, new_phone):
        if new_phone is not None and not new_phone.strip():
            raise ValueError("電話不能為空")

        if new_phone is None:
            self.__phone = new_phone
        else:
            self.__phone = new_phone.strip()

    # 電腦型號
    @property
    def computermodel(self):
        return self.__computermodel

    @computermodel.setter
    def computermodel(self, new_computermodel):
        if not new_computermodel or not new_computermodel.strip():
            raise ValueError("電腦型號不能為空")

        self.__computermodel = new_computermodel.strip()

    @property
    def has_computermodel(self):
        return bool(self.__computermodel)

    # 故障問題
    @property
    def problem(self):
        return self.__problem

    @problem.setter
    def problem(self, new_problem):
        if not new_problem or not new_problem.strip():
            raise ValueError("故障問題不能為空")

        self.__problem = new_problem.strip()



# 4. RepairOrder：維修單（物件組合）


class RepairOrder:

    def __init__(self, customer_record):
        self.status = "待維修"
        self.customer = customer_record
        self.items = []

    def total_items(self):
        total = 0
        for item in self.items:
            total += item.item_price
        return total

    def add_item(self, item):
        if not isinstance(item, RepairItem):
            raise TypeError("只能新增維修物件")
        self.items.append(item)

    def show_items(self):
        print("維修項目清單:")
        for item in self.items:
            item.show_info()
        if not self.items:
            print("無維修項目")
            return


    def complete_repair(self):
        self.status = "已完成"

    def show_info(self):
        print("----------------------")
        print("顧客姓名:", self.customer.name)
        print("電話:", self.customer.phone)
        print("電腦型號:", self.customer.computermodel)
        print("問題:", self.customer.problem)
        print("維修狀態:", self.status)

    def update_status(self, new_status):
        valid_statuses = ["待維修", "已完成", "已取消"]

        if new_status not in valid_statuses:
            print("不支援的狀態")
            return

        self.status = new_status

class RepairItem:
    def __init__(self, item_name, item_price):
        self.item_name = item_name
        self.item_price = item_price

    def show_info(self):
        print("維修項目:", self.item_name)
        print("價格:", self.item_price)

    @property
    def item_name(self):
        return self.__item_name
    @item_name.setter
    def item_name(self, new_name):
        if  new_name is None or not new_name.strip():
            raise ValueError("維修項目名稱不能為空")
        self.__item_name = new_name.strip()

    @property
    def item_price(self):
        return self.__item_price
    @item_price.setter
    def item_price(self, new_price):
        if new_price <= 0:
            raise ValueError("價格不能小於等於零")
        self.__item_price = new_price
#讓物件有自己的額外屬性
class CPU(RepairItem):
    def __init__(self, item_name, item_price, item_core, item_thread):
        super().__init__(item_name, item_price)
        self.item_core = item_core
        self.item_thread = item_thread

    def show_info(self):
        print("名稱:", self.item_name)
        print("價格:", self.item_price)
        print("核心數:", self.item_core)
        print("執行緒:", self.item_thread)



class RAM(RepairItem):
    def __init__(self, item_name, item_price, item_capacity, item_speed):
        super().__init__(item_name, item_price)
        self.item_capacity = item_capacity
        self.item_speed = item_speed


    def show_info(self):
        print("名稱:", self.item_name)
        print("價格:", self.item_price)
        print("容量:", self.item_capacity)
        print("速度:", self.item_speed)


    print("\n========讓物件額外有自己的屬性========")
cpu = CPU("Intel i7", 8000,"12core", "20thread")
cpu.show_info()
print("\n")
ram = RAM("金士頓 DDR5", 4000, "32GB", "6000MHz")
ram.show_info()



#多層繼承(A>B>C)

print("\n=====多層繼承=====")
class host(CPU):
    def __init__(self, item_name, item_price, item_core, item_thread, host_name):
        super().__init__(item_name, item_price, item_core, item_thread,)
        self.host = host_name

    def show_info(self):
        super().show_info()
        print("名稱:", self.host)

pc1 = host("ASUS", 35000, "12core", "24thread", "電競主機")
pc1.show_info()

#多重繼承(一個子類別同時繼承兩個以上父類別)
print("\n====多重繼承====")
class Canscan:
    def scan(self):
        print("掃描中....")

class Canprint:
    def print_page(self):
        print("列印文件:")


class AllInOnePrinter(Canscan, Canprint):
    pass

print(AllInOnePrinter.__mro__)
printer = AllInOnePrinter()
printer.scan()
printer.print_page()

#多型
print("\n =====多型=====")
devices =[cpu, ram, pc1]

for device in devices:
    device.show_info()

#抽象類別
print("\n ======抽象類別=====")
class Worker(ABC):
    @abstractmethod
    def work(self):
        pass

class Technician(Worker):
    def work(self):
        print("正在測試主機.....")
t = Technician()
t.work()

print("\n")

try:
    w = Worker()
    w.Work()
except TypeError as e:
    print(e)

print("\n=====組合=====")

class PowerSupply:
    def __init__(self, brand, wattage):
        if not brand:
            raise ValueError("電源供應器品牌不可為空")
        if wattage <= 0:
            raise ValueError("電供瓦數必須大於 0")
        self.brand = brand
        self.wattage = wattage

    def describe(self):
        return f"{self.brand} {self.wattage}W 電源供應器"

class DesktopPC:
    def __init__(self, pc_name, power: PowerSupply):
        if not pc_name.strip():
            raise ValueError("主機名稱不可為空白")
        if not isinstance(power, PowerSupply):
            raise TypeError("power 必須是 PowerSupply 物件")
        self.pc_name = pc_name
        self.power: PowerSupply = power

    def show_info(self):
        print("主機名稱:", self.pc_name)
        print("電供:", self.power.describe())

PowerSupply1 = PowerSupply("Seasonic", 750)
PowerSupply2 = PowerSupply("ASUS", 850)
DesktopPC1 = DesktopPC("電競主機", PowerSupply2)
DesktopPC1.show_info()





# 5. 資料轉換函式

def row_to_record(row):
    return CustomerRecord(
        row[0],
        row[1],
        row[2],
        row[3],
        row[4],
        row[5]
    )


# 6. 主程式：測試與操作


if __name__ == "__main__":


# A. Computer / Laptop 測試


    print("\n========== Computer 測試 ==========")

    computer1 = Computer("ASUS", "i7", "金士頓 32GB")
    computer1.warranty_days = 90

    computer2 = Computer("MSI", "i5", "micron 16GB")
    computer2.warranty_days = 60

    computer3 = Computer("ASUS", "i7", "威剛 32GB")
    computer3.upgrade_ram("金士頓 32GB")

    computer1.show_info()
    computer2.show_info()
    computer3.show_info()

    print("\n========== Laptop 測試 ==========")

    laptop1 = Laptop("Lenovo", "i7", "64GB", "65Wh")
    laptop1.show_info()
#cpu test

    pc3 = CPU("Intel i7", 8000,"12core", "20thread")
    pc4 = CPU("Intel i7", 8000,"12core", "20thread")

    pc3.item_price = 7500

    print("王先生的cpu價格是:", pc3.item_price)
    print("周小姐的cpu價格是:", pc4.item_price)


# B. 建立顧客測試資料


    print("\n========== CustomerRecord 測試 ==========")

    record1 = CustomerRecord(
        7, "王蛋", "1234546767",
        "MSI", "電供不足", "2025-11-22"
    )

    record2 = CustomerRecord(
        8, "周麻糬", "4546767",
        "ASUS", "電腦打不開", "2026-01-01"
    )

    record3 = CustomerRecord(
        9, "王大蛋", "4546768",
        "Lenovo", "螢幕故障", "2026-02-02"
    )

    records = [record1, record2, record3]



# C. Getter / Setter / 封裝測試


    print("\n========== 屬性驗證測試 ==========")

    # 測試顧客編號唯讀
    try:
        record2.customerid = 1
    except AttributeError:
        print("顧客編號無法修改")

    # 測試姓名
    try:
        record1.name = "   "
    except ValueError as e:
        print(e)

    print("目前姓名:", record1.name)

    # 測試電話
    record1.phone = None
    print("電話設為 None:", record1.phone)

    record1.phone = "091234555678"

    try:
        record1.phone = "   "
    except ValueError as e:
        print(e)

    print("目前電話:", record1.phone)

    # 測試電腦型號
    record1.computermodel = "ASUS"

    try:
        record1.computermodel = "  "
    except ValueError as e:
        print(e)

    print("目前電腦型號:", record1.computermodel)
    print("是否有電腦型號:", record1.has_computermodel)

    # 測試故障問題
    record1.problem = "主機無法開機"
    print("目前故障問題:", record1.problem)

    try:
        record1.problem = "   "
    except ValueError as e:
        print(e)

    print("目前故障問題:", record1.problem)


# D. 顧客搜尋測試


    print("\n========== 顧客搜尋 ==========")

    search_name = input("請輸入要查詢的顧客姓名：")

    for record in records:

        if record.name == search_name:
            record.show_self()
            break

    else:
        print("查無此顧客姓名")


# E. RepairOrder 測試（物件組合）

    print("\n========== RepairOrder 測試 ==========")

    repair1 = RepairOrder(record1)

    # 測試兩個物件是否參照同一個顧客資料
    print("維修單中的顧客:", repair1.customer.name)
    print("原始顧客資料:", record1.name)

    # 測試顧客資料修改後，維修單是否讀取到新資料
    record1.name = "王大蛋"
    print("修改後維修單中的姓名:", repair1.customer.name)

    # 測試完成維修
    repair1.complete_repair()
    repair1.show_info()

    # 建立第二張維修單
    repair2 = RepairOrder(record2)

    repair2.update_status("已取消")
    repair2.update_status("已完成")
    repair2.show_info()

    # 維修單清單


    #維修單價格
    item1 = RepairItem("CPU" , 3000)
    item2 = RepairItem("RAM" , 4000)

    item3 = RepairItem("主機板" , 5000)

    repair1 = RepairOrder(record1)
    repair2 = RepairOrder(record2)

    repair1.add_item(item1)
    repair1.add_item(item2)
    repair2.add_item(item3)

    repairs = [repair1, repair2]

    print("\n========== 待維修清單 ==========")

    for repair in repairs:

        if repair.status == "待維修":
            repair.show_info()

    print("\n========== 測試維修單價格 ==========")
    for repair in repairs:
        repair.show_items()
        print("維修單總價格:", repair.total_items())

    print("\n========== 測試維修單總價格 ==========")

    total = 0
    for repair in repairs:
        total += repair.total_items()

    print("維修單總價格:", total)

    print("\n========== 測試維修單價格不能為負數 ==========")

    item1 = RepairItem("CPU" , 3000)
    print(item1.item_price)

    item1 = RepairItem("RAM" , 5000)
    print(item1.item_price)

    try:
        item1.item_price = 0
    except ValueError as e:
        print(e)
    print(item1.item_price)

    print("\n========== 測試維修單名稱不能為空 ==========")

    item2 = RepairItem("CPU" , 3000)
    try:
        item2.item_name = "   "
    except ValueError as e:
        print(e)
    print(item2.item_name)

    item3 = RepairItem("顯示卡" ,5000 )
    try:
        item3.item_name = "   "
    except ValueError as e:
        print(e)
    print(item3.item_name)

    item4 = RepairItem("主機板" , 4000)
    try:
        item4.item_name = "   "
    except ValueError as e:
        print(e)
    print(item4.item_name)

    item5 = RepairItem("風扇" , 1000)
    try:
        item5.item_name = "   "
    except ValueError as e:
        print(e)
    print(item5.item_name)

    item1.item_name = "   CPU   "
    print(item1.item_name)

    print("\n========== 測試維修單必須為內容物 ==========")
    print("測試字串:")
    try:
        repair1.add_item("cpu")
    except TypeError as e:
        print(e)

    print("測試數字:")
    try:
        repair1.add_item(5000)
    except TypeError as e:
        print(e)

    print("測試結束")

    print("\n==========繼承測試==========")
    print(cpu.item_name)
    print(cpu.item_price)
    print(isinstance(cpu, RepairItem))
    print(isinstance(cpu, CPU))


# F. 額外 CustomerRecord 測試


    print("\n========== 額外顧客資料測試 ==========")

    record = CustomerRecord(
        1,
        "周麻糬",
        "0923456768",
        "i5-14400",
        "電腦無法開機",
        "2027-01-01"
    )

    record.show_self()

    record.problem = "無損壞"
    record.show_self()


# G. row_to_record 測試

    print("\n==========查詢客戶==========")

    simple_row = (
        2,
        "王小蛋",
        "0912345688",
        "i5-14700",
        "電供不足",
        "2025-12-22"
    )

    converted = row_to_record(simple_row)
    converted.show_self()

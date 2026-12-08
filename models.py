from abc import ABC, abstractmethod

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

class RepairService(ABC):
    def __init__(self, name, base_fee):
        self.name = name
        self.base_fee = base_fee

    @abstractmethod
    def calculate_cost(self):
        pass

    @property
    def base_fee(self):
        return self._base_fee

    @base_fee.setter
    def base_fee(self, fee_new):
        if  fee_new < 0:
            raise ValueError("價格不得小於0")
        self._base_fee = fee_new

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, new_name):
        if new_name is None or not new_name.strip():
            raise ValueError("名稱不能為空")
        self._name = new_name.strip()



class SoftwareFix(RepairService):
    def __init__(self, name, base_fee, extra_fee):
        super().__init__(name, base_fee)
        if extra_fee < 0:
            raise ValueError("價格不得小於0")
        self.extra_fee = extra_fee

    def calculate_cost(self):
        return self.base_fee + self.extra_fee

#零件更換

class PartReplacement(RepairService):
    def __init__(self, name, base_fee, part_price):
        super().__init__(name, base_fee)
        if part_price < 0:
            raise ValueError("零件價格不得小於0")
        self.part_price = part_price

    def calculate_cost(self):
        return self.base_fee + self.part_price

class RepairTicket:
    def __init__(self, ticket_price, customerid):
        self.customerid = customerid
        self.ticket_price = ticket_price
        self.service = []

    @property
    def ticket_price(self):
        return self._ticket_price

    @ticket_price.setter
    def ticket_price(self, new_price):
        if new_price < 0:
            raise ValueError("不可小於0")
        self._ticket_price = new_price

    def add_service(self, service):
        self.service.append(service)

    def total_cost(self):
        total = self.ticket_price
        for service in self.service:
            calculate_cost = service.calculate_cost()
            total += calculate_cost
        return total
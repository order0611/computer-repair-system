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
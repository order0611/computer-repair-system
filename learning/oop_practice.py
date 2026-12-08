from abc import ABC, abstractmethod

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

class RepairTicket():
    def __init__(self, ticket_price):
        self.ticket_price = ticket_price
        self.service = []

    def add_service(self, service):
        self.service.append(service)

    def total_cost(self):
        total = self.ticket_price
        for service in self.service:
            calculate_cost = service.calculate_cost()
            total += calculate_cost
        return total

ticket = RepairTicket(100)

SoftwareFix1 = SoftwareFix("windows", 500, 400)
PartReplacement1 = PartReplacement("9800X3D",10000 ,9000 )

ticket.add_service(SoftwareFix1)
ticket.add_service(PartReplacement1)

print(ticket.total_cost())
print(SoftwareFix1.calculate_cost())
print(PartReplacement1.calculate_cost())



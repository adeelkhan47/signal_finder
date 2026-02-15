from enum import Enum as PyEnum


class Enum(str, PyEnum):
    @classmethod
    def exists(cls, item):
        return item in [x.value for x in cls]

    @classmethod
    def list(cls):
        return [x.value for x in cls]

    @classmethod
    def select(cls, key):
        for member in cls:
            if member.name == key:
                return member.value


class ScheduleStatus(Enum):
    Success = "Success"
    Partial = "Partial"
    Failed = "Failed"
    Pending = "Pending"


class UserRole(Enum):
    SuperAdmin = "SuperAdmin"
    Admin = "Admin"
    Employee = "Employee"


class TaskStatus(Enum):
    Pending = "Pending"
    Submitted = "Submitted"
    Failed = "Failed"

class ContractState(Enum):
    Trial = "Trial"
    Active = "Active"
    InActive = "InActive"
    Payment_Failed = "Payment_Failed"
    Payment_Pending = "Payment_Pending"


class PaymentState(Enum):
    Approved = "Approved"
    Rejected = "Rejected"
    Pending = "Pending"



from src.models import Apartment, ApartmentSettlement, Bill, Parameters, Tenant, Transfer


class Manager:
    def __init__(self, parameters: Parameters):
        self.parameters = parameters 

        self.apartments = {}
        self.tenants = {}
        self.transfers = []
        self.bills = []
       
        self.load_data()

    def get_apartment_costs(
        self, apartment_key: str, year: int | None = None, month: int | None = None
    ) -> float:
        if apartment_key not in self.apartments:
            return 0.0

        total_cost = sum(
            bill.amount_pln
            for bill in self.bills
            if bill.apartment == apartment_key
            and (
                year is None
                or (
                    bill.settlement_year == year
                    and (month is None or bill.settlement_month == month)
                )
            )
        )
        return float(total_cost)

    def create_apartment_settlement(
        self, apartment_key: str, year: int, month: int
    ) -> ApartmentSettlement:
        total_bills = self.get_apartment_costs(apartment_key, year, month)
        total_rent = 0.0

        return ApartmentSettlement(
            apartment=apartment_key,
            month=month,
            year=year,
            total_rent_pln=total_rent,
            total_bills_pln=total_bills,
            total_due_pln=total_rent - total_bills,
        )

    def load_data(self):
        self.apartments = Apartment.from_json_file(self.parameters.apartments_json_path)
        self.tenants = Tenant.from_json_file(self.parameters.tenants_json_path)
        self.transfers = Transfer.from_json_file(self.parameters.transfers_json_path)
        self.bills = Bill.from_json_file(self.parameters.bills_json_path)

    def check_tenants_apartment_keys(self) -> bool:
        for tenant in self.tenants.values():
            if tenant.apartment not in self.apartments:
                return False
        return True